"use client";

import { useState, useRef, ChangeEvent, useMemo } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { UploadCloud, FileText, File as FileIcon, X, CheckCircle, AlertCircle, Search, Moon, Sun, ArrowRight, Download, BarChart2, Users, LayoutDashboard, Target, Trophy, TrendingUp } from "lucide-react";
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip as RechartsTooltip, ResponsiveContainer, Cell, PieChart, Pie, Legend } from 'recharts';

type Result = {
  filename: string;
  overall_score: number;
  semantic_similarity: number;
  skill_match_percentage: number;
  matching_skills: string[];
  missing_skills: string[];
  rank: number;
  experience_match_percentage?: number;
  resume_experience?: number;
  jd_experience?: number;
};

export default function Home() {
  const [activeTab, setActiveTab] = useState<"upload" | "dashboard" | "candidates">("upload");
  const [jdMode, setJdMode] = useState<"text" | "file">("text");
  const [jdText, setJdText] = useState("");
  const [jdFile, setJdFile] = useState<File | null>(null);
  const [resumes, setResumes] = useState<File[]>([]);
  
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState<Result[]>([]);
  const [jdSkills, setJdSkills] = useState<string[]>([]);
  
  const [darkMode, setDarkMode] = useState(true);
  const [minScoreFilter, setMinScoreFilter] = useState<number>(0);

  const fileInputRef = useRef<HTMLInputElement>(null);
  const jdFileInputRef = useRef<HTMLInputElement>(null);

  const toggleDarkMode = () => {
    setDarkMode(!darkMode);
    if (!darkMode) {
      document.documentElement.classList.add("dark");
    } else {
      document.documentElement.classList.remove("dark");
    }
  };

  const handleJdFileChange = (e: ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      setJdFile(e.target.files[0]);
    }
  };

  const handleResumeFileChange = (e: ChangeEvent<HTMLInputElement>) => {
    if (e.target.files) {
      const newFiles = Array.from(e.target.files);
      setResumes((prev) => [...prev, ...newFiles]);
    }
  };

  const removeResume = (index: number) => {
    setResumes((prev) => prev.filter((_, i) => i !== index));
  };

  const analyzeResumes = async () => {
    if ((jdMode === "text" && !jdText) || (jdMode === "file" && !jdFile)) {
      alert("Please provide a Job Description");
      return;
    }
    if (resumes.length === 0) {
      alert("Please upload at least one resume");
      return;
    }

    setLoading(true);
    try {
      const formData = new FormData();
      if (jdMode === "text") {
        formData.append("job_description", jdText);
      } else {
        if (jdFile) formData.append("job_description_file", jdFile);
      }

      resumes.forEach((file) => {
        formData.append("resumes", file);
      });

      const response = await fetch("http://localhost:8000/api/analyze", {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error("Failed to analyze");
      }

      const data = await response.json();
      setResults(data.results);
      setJdSkills(data.jd_skills);
      setActiveTab("dashboard");
    } catch (error) {
      console.error(error);
      alert("Error analyzing resumes");
    } finally {
      setLoading(false);
    }
  };

  const exportResults = () => {
    const csvContent = "data:text/csv;charset=utf-8," 
      + "Rank,Filename,Overall Score,Semantic Similarity,Skill Match %,Experience Match %,Resume Exp,JD Exp,Matching Skills,Missing Skills\n"
      + results.map(r => 
        `${r.rank},${r.filename},${r.overall_score},${r.semantic_similarity},${r.skill_match_percentage},${r.experience_match_percentage || 0},${r.resume_experience || 0},${r.jd_experience || 0},"${r.matching_skills.join(', ')}","${r.missing_skills.join(', ')}"`
      ).join("\n");
      
    const encodedUri = encodeURI(csvContent);
    const link = document.createElement("a");
    link.setAttribute("href", encodedUri);
    link.setAttribute("download", "resume_rankings.csv");
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  // Analytics Calculations
  const averageScore = useMemo(() => {
    if (results.length === 0) return 0;
    return results.reduce((acc, curr) => acc + curr.overall_score, 0) / results.length;
  }, [results]);

  const topCandidate = useMemo(() => {
    return results.length > 0 ? results[0] : null;
  }, [results]);

  const highlyQualifiedCount = useMemo(() => {
    return results.filter(r => r.overall_score >= 80).length;
  }, [results]);

  const scoreDistribution = useMemo(() => {
    const bins = { "0-20": 0, "20-40": 0, "40-60": 0, "60-80": 0, "80-100": 0 };
    results.forEach(r => {
      if (r.overall_score < 20) bins["0-20"]++;
      else if (r.overall_score < 40) bins["20-40"]++;
      else if (r.overall_score < 60) bins["40-60"]++;
      else if (r.overall_score < 80) bins["60-80"]++;
      else bins["80-100"]++;
    });
    return Object.keys(bins).map(key => ({ name: key, count: bins[key as keyof typeof bins] }));
  }, [results]);

  const missingSkillsData = useMemo(() => {
    const counts: Record<string, number> = {};
    results.forEach(r => {
      r.missing_skills.forEach(skill => {
        counts[skill] = (counts[skill] || 0) + 1;
      });
    });
    return Object.entries(counts)
      .map(([name, count]) => ({ name, count }))
      .sort((a, b) => b.count - a.count)
      .slice(0, 10);
  }, [results]);

  const filteredResults = useMemo(() => {
    return results.filter(r => r.overall_score >= minScoreFilter);
  }, [results, minScoreFilter]);

  return (
    <div className={`min-h-screen transition-colors duration-300 ${darkMode ? "dark" : ""}`}>
      <div className="bg-[var(--background)] text-[var(--foreground)] min-h-screen font-sans selection:bg-indigo-500/30 flex flex-col">
        {/* Navbar */}
        <nav className="sticky top-0 z-50 glass border-b border-white/10 px-6 py-4 flex justify-between items-center">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-600 to-purple-600 flex items-center justify-center text-white font-bold shadow-lg shadow-indigo-500/30">
              AI
            </div>
            <h1 className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-indigo-500 to-purple-500 tracking-tight">
              Nexus Screener
            </h1>
          </div>
          <div className="flex items-center gap-6">
            {results.length > 0 && (
              <div className="flex gap-1 bg-[var(--secondary)] p-1 rounded-lg">
                <button 
                  onClick={() => setActiveTab("upload")}
                  className={`px-4 py-1.5 rounded-md text-sm font-medium transition-all flex items-center gap-2 ${activeTab === "upload" ? "bg-[var(--background)] shadow-sm text-indigo-500" : "text-[var(--muted-foreground)] hover:text-[var(--foreground)]"}`}
                >
                  <UploadCloud size={16} /> New Scan
                </button>
                <button 
                  onClick={() => setActiveTab("dashboard")}
                  className={`px-4 py-1.5 rounded-md text-sm font-medium transition-all flex items-center gap-2 ${activeTab === "dashboard" ? "bg-[var(--background)] shadow-sm text-indigo-500" : "text-[var(--muted-foreground)] hover:text-[var(--foreground)]"}`}
                >
                  <LayoutDashboard size={16} /> Analytics
                </button>
                <button 
                  onClick={() => setActiveTab("candidates")}
                  className={`px-4 py-1.5 rounded-md text-sm font-medium transition-all flex items-center gap-2 ${activeTab === "candidates" ? "bg-[var(--background)] shadow-sm text-indigo-500" : "text-[var(--muted-foreground)] hover:text-[var(--foreground)]"}`}
                >
                  <Users size={16} /> Candidates
                </button>
              </div>
            )}
            <button
              onClick={toggleDarkMode}
              className="p-2 rounded-full hover:bg-[var(--secondary)] transition-colors"
            >
              {darkMode ? <Sun size={20} className="text-yellow-400" /> : <Moon size={20} className="text-slate-700" />}
            </button>
          </div>
        </nav>

        <main className="flex-1 max-w-7xl w-full mx-auto px-6 py-10">
          
          {/* UPLOAD TAB */}
          <AnimatePresence mode="wait">
            {activeTab === "upload" && (
              <motion.div 
                key="upload"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -20 }}
                className="space-y-12"
              >
                <div className="text-center space-y-4">
                  <h2 className="text-4xl md:text-5xl font-extrabold tracking-tight">
                    Intelligent Resume <span className="text-transparent bg-clip-text bg-gradient-to-r from-indigo-500 to-purple-500">Screening</span>
                  </h2>
                  <p className="text-lg text-[var(--muted-foreground)] max-w-2xl mx-auto">
                    Upload your job description and resumes. Our advanced AI model evaluates semantic context and skill matches to find the best candidates instantly.
                  </p>
                </div>

                <div className="grid md:grid-cols-2 gap-8">
                  {/* Job Description Panel */}
                  <div className="rounded-2xl border border-[var(--border)] bg-[var(--card)] p-6 shadow-xl shadow-indigo-500/5 relative overflow-hidden group hover:border-indigo-500/50 transition-colors">
                    <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-indigo-500 to-purple-500 transform origin-left scale-x-0 group-hover:scale-x-100 transition-transform duration-500"></div>
                    <h3 className="text-xl font-semibold mb-6 flex items-center gap-2">
                      <FileText className="text-indigo-500" />
                      Job Description
                    </h3>
                    
                    <div className="flex bg-[var(--secondary)] p-1 rounded-lg mb-6 w-max">
                      <button 
                        onClick={() => setJdMode("text")}
                        className={`px-4 py-2 rounded-md text-sm font-medium transition-all ${jdMode === "text" ? "bg-[var(--background)] shadow-sm text-[var(--foreground)]" : "text-[var(--muted-foreground)] hover:text-[var(--foreground)]"}`}
                      >
                        Text Input
                      </button>
                      <button 
                        onClick={() => setJdMode("file")}
                        className={`px-4 py-2 rounded-md text-sm font-medium transition-all ${jdMode === "file" ? "bg-[var(--background)] shadow-sm text-[var(--foreground)]" : "text-[var(--muted-foreground)] hover:text-[var(--foreground)]"}`}
                      >
                        File Upload
                      </button>
                    </div>

                    {jdMode === "text" ? (
                      <textarea
                        className="w-full h-48 bg-[var(--background)] border border-[var(--border)] rounded-xl p-4 focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none resize-none transition-all"
                        placeholder="Paste the job description here..."
                        value={jdText}
                        onChange={(e) => setJdText(e.target.value)}
                      />
                    ) : (
                      <div 
                        className="w-full h-48 border-2 border-dashed border-[var(--border)] rounded-xl flex flex-col items-center justify-center cursor-pointer hover:border-indigo-500 hover:bg-indigo-500/5 transition-all"
                        onClick={() => jdFileInputRef.current?.click()}
                      >
                        <input 
                          type="file" 
                          ref={jdFileInputRef} 
                          className="hidden" 
                          accept=".pdf,.txt"
                          onChange={handleJdFileChange}
                        />
                        {jdFile ? (
                          <div className="flex flex-col items-center text-indigo-500">
                            <FileIcon size={40} className="mb-2" />
                            <span className="font-medium">{jdFile.name}</span>
                            <span className="text-xs text-[var(--muted-foreground)] mt-1">{(jdFile.size / 1024).toFixed(1)} KB</span>
                          </div>
                        ) : (
                          <div className="flex flex-col items-center text-[var(--muted-foreground)]">
                            <UploadCloud size={40} className="mb-2 opacity-50" />
                            <span className="font-medium">Click to upload JD</span>
                            <span className="text-xs mt-1">PDF or TXT up to 5MB</span>
                          </div>
                        )}
                      </div>
                    )}
                  </div>

                  {/* Resumes Panel */}
                  <div className="rounded-2xl border border-[var(--border)] bg-[var(--card)] p-6 shadow-xl shadow-purple-500/5 relative overflow-hidden group hover:border-purple-500/50 transition-colors">
                    <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-purple-500 to-pink-500 transform origin-left scale-x-0 group-hover:scale-x-100 transition-transform duration-500"></div>
                    <div className="flex justify-between items-center mb-6">
                      <h3 className="text-xl font-semibold flex items-center gap-2">
                        <Users className="text-purple-500" />
                        Candidate Resumes
                      </h3>
                      <span className="bg-[var(--secondary)] text-[var(--secondary-foreground)] px-3 py-1 rounded-full text-xs font-bold">
                        {resumes.length} Added
                      </span>
                    </div>

                    <div 
                      className="w-full h-32 border-2 border-dashed border-[var(--border)] rounded-xl flex flex-col items-center justify-center cursor-pointer hover:border-purple-500 hover:bg-purple-500/5 transition-all mb-4"
                      onClick={() => fileInputRef.current?.click()}
                    >
                      <input 
                        type="file" 
                        ref={fileInputRef} 
                        className="hidden" 
                        multiple 
                        accept=".pdf"
                        onChange={handleResumeFileChange}
                      />
                      <UploadCloud size={32} className="mb-2 text-[var(--muted-foreground)] opacity-50" />
                      <span className="font-medium text-[var(--muted-foreground)]">Upload multiple PDFs</span>
                    </div>

                    <div className="max-h-40 overflow-y-auto pr-2 space-y-2 custom-scrollbar">
                      <AnimatePresence>
                        {resumes.map((file, idx) => (
                          <motion.div 
                            key={`${file.name}-${idx}`}
                            initial={{ opacity: 0, height: 0 }}
                            animate={{ opacity: 1, height: "auto" }}
                            exit={{ opacity: 0, height: 0 }}
                            className="flex items-center justify-between bg-[var(--secondary)] p-3 rounded-lg"
                          >
                            <div className="flex items-center gap-3 overflow-hidden">
                              <FileIcon size={16} className="text-purple-500 flex-shrink-0" />
                              <span className="text-sm truncate">{file.name}</span>
                            </div>
                            <button 
                              onClick={() => removeResume(idx)}
                              className="text-[var(--muted-foreground)] hover:text-[var(--destructive)] transition-colors p-1"
                            >
                              <X size={16} />
                            </button>
                          </motion.div>
                        ))}
                      </AnimatePresence>
                    </div>
                  </div>
                </div>

                <div className="flex justify-center">
                  <motion.button
                    whileHover={{ scale: 1.05 }}
                    whileTap={{ scale: 0.95 }}
                    onClick={analyzeResumes}
                    disabled={loading}
                    className={`
                      relative overflow-hidden px-8 py-4 rounded-full font-bold text-lg text-white shadow-lg shadow-indigo-500/30
                      ${loading ? 'bg-indigo-400 cursor-not-allowed' : 'bg-gradient-to-r from-indigo-600 to-purple-600 hover:shadow-indigo-500/50'}
                      transition-all duration-300 flex items-center gap-2
                    `}
                  >
                    {loading ? (
                      <>
                        <div className="w-5 h-5 border-2 border-white/30 border-t-white rounded-full animate-spin"></div>
                        Analyzing Context...
                      </>
                    ) : (
                      <>
                        <Search size={20} />
                        Analyze Candidates
                        <ArrowRight size={20} />
                      </>
                    )}
                  </motion.button>
                </div>
              </motion.div>
            )}

            {/* DASHBOARD TAB */}
            {activeTab === "dashboard" && results.length > 0 && (
              <motion.div 
                key="dashboard"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -20 }}
                className="space-y-8"
              >
                <div>
                  <h2 className="text-3xl font-bold mb-2">Analytics Overview</h2>
                  <p className="text-[var(--muted-foreground)]">Comprehensive metrics based on {results.length} processed applications.</p>
                </div>

                {/* Summary Cards */}
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                  <div className="bg-[var(--card)] p-6 rounded-2xl border border-[var(--border)] shadow-sm flex flex-col">
                    <div className="flex items-center justify-between mb-4">
                      <span className="text-sm font-medium text-[var(--muted-foreground)]">Total Processed</span>
                      <div className="p-2 bg-blue-500/10 rounded-lg text-blue-500"><Users size={20} /></div>
                    </div>
                    <span className="text-3xl font-bold">{results.length}</span>
                    <span className="text-xs text-[var(--muted-foreground)] mt-2">Resumes analyzed</span>
                  </div>

                  <div className="bg-[var(--card)] p-6 rounded-2xl border border-[var(--border)] shadow-sm flex flex-col">
                    <div className="flex items-center justify-between mb-4">
                      <span className="text-sm font-medium text-[var(--muted-foreground)]">Average Match</span>
                      <div className="p-2 bg-indigo-500/10 rounded-lg text-indigo-500"><Target size={20} /></div>
                    </div>
                    <span className="text-3xl font-bold">{averageScore.toFixed(1)}%</span>
                    <span className="text-xs text-[var(--muted-foreground)] mt-2">Across all candidates</span>
                  </div>

                  <div className="bg-[var(--card)] p-6 rounded-2xl border border-[var(--border)] shadow-sm flex flex-col">
                    <div className="flex items-center justify-between mb-4">
                      <span className="text-sm font-medium text-[var(--muted-foreground)]">Highly Qualified</span>
                      <div className="p-2 bg-emerald-500/10 rounded-lg text-emerald-500"><TrendingUp size={20} /></div>
                    </div>
                    <span className="text-3xl font-bold text-emerald-500">{highlyQualifiedCount}</span>
                    <span className="text-xs text-[var(--muted-foreground)] mt-2">Candidates &gt;80% score</span>
                  </div>

                  <div className="bg-[var(--card)] p-6 rounded-2xl border border-[var(--border)] shadow-sm flex flex-col">
                    <div className="flex items-center justify-between mb-4">
                      <span className="text-sm font-medium text-[var(--muted-foreground)]">Top Score</span>
                      <div className="p-2 bg-purple-500/10 rounded-lg text-purple-500"><Trophy size={20} /></div>
                    </div>
                    <span className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-purple-500 to-pink-500">
                      {topCandidate?.overall_score}%
                    </span>
                    <span className="text-xs text-[var(--muted-foreground)] mt-2 truncate" title={topCandidate?.filename}>
                      {topCandidate?.filename}
                    </span>
                  </div>
                </div>

                <div className="grid lg:grid-cols-2 gap-8">
                  {/* Score Distribution Chart */}
                  <div className="bg-[var(--card)] p-6 rounded-2xl border border-[var(--border)] shadow-sm">
                    <h3 className="text-lg font-bold mb-6 flex items-center gap-2">
                      <BarChart2 className="text-indigo-500" />
                      Score Distribution
                    </h3>
                    <div className="h-[300px] w-full">
                      <ResponsiveContainer width="100%" height="100%">
                        <BarChart data={scoreDistribution}>
                          <CartesianGrid strokeDasharray="3 3" stroke="var(--border)" vertical={false} />
                          <XAxis dataKey="name" stroke="var(--muted-foreground)" fontSize={12} tickLine={false} axisLine={false} />
                          <YAxis stroke="var(--muted-foreground)" fontSize={12} tickLine={false} axisLine={false} allowDecimals={false} />
                          <RechartsTooltip 
                            cursor={{ fill: 'var(--secondary)' }}
                            contentStyle={{ backgroundColor: 'var(--card)', borderColor: 'var(--border)', borderRadius: '8px', color: 'var(--foreground)' }}
                          />
                          <Bar dataKey="count" radius={[4, 4, 0, 0]}>
                            {scoreDistribution.map((entry, index) => {
                              let color = "#EF4444"; // red
                              if (entry.name === "60-80") color = "#F59E0B"; // yellow
                              if (entry.name === "80-100") color = "#10B981"; // green
                              return <Cell key={`cell-${index}`} fill={color} />;
                            })}
                          </Bar>
                        </BarChart>
                      </ResponsiveContainer>
                    </div>
                  </div>

                  {/* Top Missing Skills */}
                  <div className="bg-[var(--card)] p-6 rounded-2xl border border-[var(--border)] shadow-sm">
                    <h3 className="text-lg font-bold mb-6 flex items-center gap-2">
                      <AlertCircle className="text-rose-500" />
                      Most Frequent Missing Skills
                    </h3>
                    <div className="h-[300px] w-full">
                      <ResponsiveContainer width="100%" height="100%">
                        <BarChart data={missingSkillsData} layout="vertical" margin={{ left: 20 }}>
                          <CartesianGrid strokeDasharray="3 3" stroke="var(--border)" horizontal={false} />
                          <XAxis type="number" stroke="var(--muted-foreground)" fontSize={12} tickLine={false} axisLine={false} allowDecimals={false} />
                          <YAxis dataKey="name" type="category" stroke="var(--foreground)" fontSize={12} tickLine={false} axisLine={false} width={100} />
                          <RechartsTooltip 
                            cursor={{ fill: 'var(--secondary)' }}
                            contentStyle={{ backgroundColor: 'var(--card)', borderColor: 'var(--border)', borderRadius: '8px', color: 'var(--foreground)' }}
                          />
                          <Bar dataKey="count" fill="#EF4444" radius={[0, 4, 4, 0]} barSize={20} />
                        </BarChart>
                      </ResponsiveContainer>
                    </div>
                  </div>
                </div>

              </motion.div>
            )}

            {/* CANDIDATES TAB */}
            {activeTab === "candidates" && results.length > 0 && (
              <motion.div 
                key="candidates"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -20 }}
                className="space-y-6"
              >
                <div className="flex flex-col md:flex-row justify-between items-start md:items-end gap-4 mb-8">
                  <div>
                    <h2 className="text-3xl font-bold mb-2">Candidate Rankings</h2>
                    <p className="text-[var(--muted-foreground)]">Showing {filteredResults.length} of {results.length} candidates</p>
                  </div>
                  <div className="flex items-center gap-4 w-full md:w-auto">
                    <div className="flex-1 md:w-48 bg-[var(--card)] border border-[var(--border)] p-2 px-4 rounded-xl flex items-center gap-3">
                      <span className="text-sm font-medium whitespace-nowrap">Min Score: {minScoreFilter}%</span>
                      <input 
                        type="range" 
                        min="0" max="100" 
                        value={minScoreFilter}
                        onChange={(e) => setMinScoreFilter(parseInt(e.target.value))}
                        className="w-full accent-indigo-500"
                      />
                    </div>
                    <button 
                      onClick={exportResults}
                      className="flex items-center gap-2 px-4 py-3 bg-[var(--secondary)] hover:bg-[var(--border)] rounded-xl transition-colors text-sm font-medium flex-shrink-0"
                    >
                      <Download size={16} />
                      Export CSV
                    </button>
                  </div>
                </div>

                <div className="space-y-6">
                  {filteredResults.length === 0 && (
                    <div className="text-center py-20 bg-[var(--card)] rounded-2xl border border-[var(--border)]">
                      <AlertCircle size={48} className="mx-auto text-[var(--muted-foreground)] mb-4 opacity-50" />
                      <h3 className="text-xl font-medium">No candidates match this filter</h3>
                      <p className="text-[var(--muted-foreground)] mt-2">Try lowering the minimum score requirement.</p>
                    </div>
                  )}

                  {filteredResults.map((result, idx) => (
                    <motion.div 
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ delay: idx * 0.05 }}
                      key={idx}
                      className="bg-[var(--card)] border border-[var(--border)] rounded-2xl p-6 shadow-sm hover:shadow-md hover:border-indigo-500/30 transition-all"
                    >
                      <div className="flex flex-col lg:flex-row gap-6 items-start lg:items-center">
                        <div className={`flex items-center justify-center w-16 h-16 rounded-full border text-2xl font-bold flex-shrink-0 ${
                          result.overall_score >= 80 ? 'bg-emerald-500/10 border-emerald-500/20 text-emerald-500' :
                          result.overall_score >= 60 ? 'bg-yellow-500/10 border-yellow-500/20 text-yellow-500' :
                          'bg-rose-500/10 border-rose-500/20 text-rose-500'
                        }`}>
                          #{result.rank}
                        </div>
                        
                        <div className="flex-1 min-w-0">
                          <h4 className="text-xl font-bold mb-2 truncate" title={result.filename}>{result.filename}</h4>
                          <div className="flex flex-wrap gap-4 text-sm text-[var(--muted-foreground)]">
                            <span className="flex items-center gap-1 bg-[var(--secondary)] px-2 py-1 rounded-md">
                              <span className="w-2 h-2 rounded-full bg-indigo-500"></span>
                              Semantic Sim: <strong className="text-[var(--foreground)]">{(result.semantic_similarity * 100).toFixed(1)}%</strong>
                            </span>
                            <span className="flex items-center gap-1 bg-[var(--secondary)] px-2 py-1 rounded-md">
                              <span className="w-2 h-2 rounded-full bg-purple-500"></span>
                              Skill Match: <strong className="text-[var(--foreground)]">{result.skill_match_percentage.toFixed(1)}%</strong>
                            </span>
                            <span className="flex items-center gap-1 bg-[var(--secondary)] px-2 py-1 rounded-md">
                              <span className="w-2 h-2 rounded-full bg-blue-500"></span>
                              Exp Match: <strong className="text-[var(--foreground)]">{result.experience_match_percentage?.toFixed(1) || '0.0'}% ({result.resume_experience || 0} yrs)</strong>
                            </span>
                          </div>
                        </div>

                        <div className="text-right flex-shrink-0 bg-[var(--background)] p-4 rounded-xl border border-[var(--border)]">
                          <div className="text-xs text-[var(--muted-foreground)] mb-1 uppercase font-bold tracking-wider">Overall Match</div>
                          <div className={`text-3xl font-black ${
                            result.overall_score >= 80 ? 'text-emerald-500' :
                            result.overall_score >= 60 ? 'text-yellow-500' :
                            'text-rose-500'
                          }`}>
                            {result.overall_score}%
                          </div>
                        </div>
                      </div>

                      <div className="mt-6 pt-6 border-t border-[var(--border)] grid md:grid-cols-2 gap-6">
                        <div>
                          <div className="text-sm font-medium mb-3 flex items-center gap-2 text-emerald-600 dark:text-emerald-400">
                            <CheckCircle size={16} />
                            Matching Skills ({result.matching_skills.length})
                          </div>
                          <div className="flex flex-wrap gap-2 max-h-32 overflow-y-auto custom-scrollbar pr-2">
                            {result.matching_skills.map((skill, i) => (
                              <span key={i} className="px-2.5 py-1 bg-emerald-500/10 text-emerald-600 dark:text-emerald-400 rounded-md text-xs font-semibold border border-emerald-500/20">
                                {skill}
                              </span>
                            ))}
                            {result.matching_skills.length === 0 && (
                              <span className="text-sm text-[var(--muted-foreground)] italic">No specific matching skills found</span>
                            )}
                          </div>
                        </div>
                        
                        <div>
                          <div className="text-sm font-medium mb-3 flex items-center gap-2 text-rose-600 dark:text-rose-400">
                            <AlertCircle size={16} />
                            Missing Skills ({result.missing_skills.length})
                          </div>
                          <div className="flex flex-wrap gap-2 max-h-32 overflow-y-auto custom-scrollbar pr-2">
                            {result.missing_skills.map((skill, i) => (
                              <span key={i} className="px-2.5 py-1 bg-rose-500/10 text-rose-600 dark:text-rose-400 rounded-md text-xs font-semibold border border-rose-500/20">
                                {skill}
                              </span>
                            ))}
                            {result.missing_skills.length === 0 && (
                              <span className="text-sm text-[var(--muted-foreground)] italic">All requirements met!</span>
                            )}
                          </div>
                        </div>
                      </div>
                    </motion.div>
                  ))}
                </div>
              </motion.div>
            )}
          </AnimatePresence>

        </main>
      </div>
    </div>
  );
}
