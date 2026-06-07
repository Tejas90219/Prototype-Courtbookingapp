import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="InnoConsult - Basketball Hub Aalen",
    page_icon="🏀",
    layout="wide",
    initial_sidebar_state="expanded"
)

with st.sidebar:
    st.image("https://placehold.co/300x100/18181c/deff9a?text=InnoConsult+e.V.", use_container_width=True)
    st.markdown("### 📋 Project Metadata")
    st.info("**Client:** Laith Alsabbagh\n\n**Topic:** Strategic Business Model for Industrial Facility Conversion")
    
    st.markdown("---")
    st.markdown("### 👥 Project Team")
    st.markdown("- **Tejas Rajguru** (Project Lead)")
    st.markdown("- **Krisha Dalal** (Marketing & AI)")
    st.markdown("- **Dhairy Trivedi** (Marketing & AI)")
    
    st.markdown("---")
    st.markdown("### ⏱️ Project Cost & Timeline")
    st.metric(label="Total Effort", value="9 Consulting Days", delta="Budget Lock")
    st.metric(label="Project Fee (Net)", value="2,700 €", delta="Approved")
    st.caption("Timeline: May 11, 2026 – May 29, 2026")
    
    st.markdown("---")
    st.markdown("### 🚀 Strategic Milestones")
    st.success("✔️ Phase 1: Initiation (May 11-13)")
    st.success("✔️ Phase 2: Market Research (May 15-18)")
    st.warning("⏳ Phase 3: Competitor Analysis (May 20-22)")
    st.error("❌ Phase 4: Business Model (May 25-27)")
    st.error("❌ Phase 5: Final Handover (May 29)")

st.title("🏀 Basketball Hub Aalen — Interactive Prototype")
st.markdown(
    "Welcome to the interactive digital journey concept for the upcoming Basketball Hub in Aalen. "
    "Below is the mobile-first application designed for booking courts, finding pick-up games, and coaching. "
    "Use this interactive viewport during your presentation pitch!"
)

# Embedding the entire custom HTML prototype in a clean multi-line string
html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HubConnect Aalen - Basketball Booking & Community</title>
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
    <!-- FontAwesome Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        brand: {
                            lime: '#deff9a',
                            dark: '#0d0d0d',
                            gray: '#18181c',
                            card: '#22222a',
                            accent: '#3b3b4f'
                        }
                    },
                    fontFamily: {
                        sans: ['Plus Jakarta Sans', 'sans-serif'],
                        display: ['Space Grotesk', 'sans-serif']
                    }
                }
            }
        }
    </script>
    <style>
        body {
            font-family: 'Plus Jakarta Sans', sans-serif;
            background-color: #0d0d0d;
            color: #f3f4f6;
            -webkit-tap-highlight-color: transparent;
        }
        .display-font {
            font-family: 'Space Grotesk', sans-serif;
        }
        /* Custom Scrollbar */
        ::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        ::-webkit-scrollbar-track {
            background: #0d0d0d;
        }
        ::-webkit-scrollbar-thumb {
            background: #3b3b4f;
            border-radius: 10px;
        }
        /* Active Navigation Ring Glow */
        .nav-active {
            color: #deff9a !important;
            text-shadow: 0 0 10px rgba(222, 255, 154, 0.4);
        }
    </style>
</head>
<body class="flex justify-center items-center min-h-screen p-0 bg-brand-dark">

    <!-- Smartphone Viewport Container -->
    <div class="relative w-full max-w-md h-[820px] bg-brand-dark shadow-[0_0_80px_rgba(0,0,0,0.8)] overflow-hidden flex flex-col justify-between">
        
        <!-- Premium UI Status Bar -->
        <div class="flex justify-between items-center px-6 pt-4 pb-2 bg-brand-dark z-20 text-xs text-zinc-400">
            <span class="font-bold">12:20 <span class="text-[10px] text-brand-lime font-medium">● LIVE DEMO</span></span>
            <div class="flex items-center gap-2">
                <span class="text-[10px] px-2 py-0.5 bg-brand-lime/10 text-brand-lime rounded-full border border-brand-lime/20 font-medium">Aalen Hub</span>
                <i class="fa-solid fa-wifi"></i>
                <i class="fa-solid fa-battery-three-quarters"></i>
            </div>
        </div>

        <!-- Global Alert Box -->
        <div id="toast-message" class="absolute top-16 left-4 right-4 bg-brand-lime text-brand-dark px-4 py-3 rounded-2xl shadow-xl font-semibold flex items-center gap-3 transform translate-y-[-120%] transition-transform duration-300 z-50">
            <i class="fa-solid fa-circle-check text-xl"></i>
            <span id="toast-text" class="text-sm">Action completed successfully!</span>
        </div>

        <!-- Header -->
        <div class="px-6 py-3 bg-brand-dark border-b border-zinc-800 flex justify-between items-center z-10">
            <div>
                <p class="text-[10px] uppercase tracking-widest text-zinc-500 font-bold">InnoConsult Prototype</p>
                <h1 class="text-2xl font-bold display-font text-white">THE <span class="text-brand-lime">HUB</span></h1>
            </div>
            <div class="flex items-center gap-3">
                <button onclick="switchTab('profile')" class="relative w-10 h-10 rounded-full border-2 border-brand-lime/50 overflow-hidden focus:outline-none hover:border-brand-lime transition-colors">
                    <img id="user-avatar" src="https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&q=80&w=100" alt="Player profile" class="w-full h-full object-cover">
                </button>
            </div>
        </div>

        <!-- Main Content Scroll Area -->
        <div id="main-content" class="flex-grow overflow-y-auto px-5 py-4 space-y-6 pb-24">

            <!-- SECTION 1: BOOKINGS TAB -->
            <div id="tab-booking" class="tab-content space-y-6">
                <!-- Promo banner -->
                <div class="relative rounded-3xl overflow-hidden bg-gradient-to-br from-brand-lime/20 via-zinc-900 to-zinc-900 border border-brand-lime/20 p-5">
                    <div class="max-w-[70%]">
                        <span class="text-[10px] font-bold bg-brand-lime/20 text-brand-lime px-2 py-1 rounded-full">SPECIAL OFFER</span>
                        <h2 class="text-lg font-bold display-font mt-2 text-white">Indoor Warehouse Courts</h2>
                        <p class="text-xs text-zinc-400 mt-1">Book premium courts in Aalen instantly. No membership required.</p>
                    </div>
                    <div class="absolute right-4 bottom-0 top-0 flex items-center">
                        <i class="fa-solid fa-basketball text-6xl text-brand-lime/20 rotate-12"></i>
                    </div>
                </div>

                <!-- Select Court Section -->
                <div>
                    <h3 class="text-sm font-semibold text-zinc-300 uppercase tracking-wider mb-3">1. Select Your Arena</h3>
                    <div class="grid grid-cols-2 gap-3" id="courts-grid">
                        <!-- Loaded dynamically -->
                    </div>
                </div>

                <!-- Select Date Section -->
                <div>
                    <h3 class="text-sm font-semibold text-zinc-300 uppercase tracking-wider mb-3">2. Select Date</h3>
                    <div class="flex gap-2 overflow-x-auto pb-2" id="date-slider">
                        <!-- Loaded dynamically -->
                    </div>
                </div>

                <!-- Select Time Slots -->
                <div>
                    <div class="flex justify-between items-center mb-3">
                        <h3 class="text-sm font-semibold text-zinc-300 uppercase tracking-wider">3. Available Slots</h3>
                        <span class="text-xs text-zinc-500">60-minute sessions</span>
                    </div>
                    <div class="grid grid-cols-3 gap-2" id="time-grid">
                        <!-- Loaded dynamically -->
                    </div>
                </div>

                <!-- Complete Booking Button -->
                <div class="pt-2">
                    <button onclick="confirmBooking()" class="w-full bg-brand-lime text-brand-dark py-4 rounded-2xl font-bold display-font text-center shadow-lg shadow-brand-lime/10 hover:bg-white hover:shadow-white/10 active:scale-95 transition-all flex justify-center items-center gap-2">
                        <span>CONFIRM BOOKING NOW</span>
                        <i class="fa-solid fa-arrow-right"></i>
                    </button>
                </div>
            </div>

            <!-- SECTION 2: OPEN RUNS (COMMUNITY MATCHES) -->
            <div id="tab-community" class="tab-content hidden space-y-6">
                <div class="flex justify-between items-center">
                    <div>
                        <h2 class="text-xl font-bold display-font text-white">Open Runs</h2>
                        <p class="text-xs text-zinc-400">Join pick-up matches in the Aalen region</p>
                    </div>
                    <button onclick="openCreateRunModal()" class="bg-brand-lime/10 border border-brand-lime/30 text-brand-lime hover:bg-brand-lime hover:text-brand-dark px-3 py-2 rounded-xl text-xs font-bold transition-all flex items-center gap-1">
                        <i class="fa-solid fa-plus"></i> Host Run
                    </button>
                </div>

                <div class="flex gap-2 pb-2 overflow-x-auto">
                    <button class="px-4 py-2 bg-brand-lime text-brand-dark rounded-full text-xs font-semibold whitespace-nowrap">All Runs</button>
                    <button class="px-4 py-2 bg-zinc-900 border border-zinc-800 text-zinc-400 rounded-full text-xs font-semibold whitespace-nowrap">Intermediate</button>
                    <button class="px-4 py-2 bg-zinc-900 border border-zinc-800 text-zinc-400 rounded-full text-xs font-semibold whitespace-nowrap">Beginner Friendly</button>
                </div>

                <div class="space-y-3" id="runs-list">
                    <!-- Loaded dynamically -->
                </div>
            </div>

            <!-- SECTION 3: AI COACH / ASSISTANT -->
            <div id="tab-ai" class="tab-content hidden flex flex-col h-full space-y-4">
                <div>
                    <h2 class="text-xl font-bold display-font text-white">HubBot <span class="text-brand-lime">AI</span> Assistant</h2>
                    <p class="text-xs text-zinc-400">Ask anything about training, slots, or sports parameters in Aalen</p>
                </div>

                <div id="chat-box" class="flex-grow bg-zinc-900/50 border border-zinc-800/80 rounded-2xl p-4 h-[380px] overflow-y-auto space-y-4 text-sm flex flex-col">
                    <div class="bg-brand-lime/10 border border-brand-lime/10 p-3 rounded-2xl text-zinc-300 max-w-[85%] self-start">
                        <p class="font-bold text-xs text-brand-lime mb-1"><i class="fa-solid fa-robot mr-1"></i> HubBot</p>
                        Servus! I'm your digital court assistant for the Basketball Hub Aalen. I can help you plan your workouts or explain local schedules!
                    </div>
                </div>

                <div class="flex items-center gap-2">
                    <input type="text" id="chat-input" placeholder="Ask about schedules, workouts..." class="flex-grow bg-zinc-900 border border-zinc-800 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-brand-lime text-white placeholder-zinc-500">
                    <button onclick="sendChatMessage()" class="w-12 h-12 bg-brand-lime text-brand-dark rounded-xl flex items-center justify-center hover:bg-white transition-all">
                        <i class="fa-solid fa-paper-plane"></i>
                    </button>
                </div>
            </div>

            <!-- SECTION 4: PROFILE -->
            <div id="tab-profile" class="tab-content hidden space-y-6">
                <div class="bg-gradient-to-r from-zinc-900 to-zinc-800 border border-zinc-800 rounded-3xl p-6 flex items-center gap-4">
                    <div class="w-16 h-16 rounded-full overflow-hidden border-2 border-brand-lime">
                        <img src="https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&q=80&w=100" alt="Player profile" class="w-full h-full object-cover">
                    </div>
                    <div>
                        <h2 class="text-xl font-bold display-font text-white">Laith Alsabbagh</h2>
                        <p class="text-xs text-zinc-400">IBW Student & Founder</p>
                        <div class="flex gap-2 mt-2">
                            <span class="text-[10px] bg-brand-lime/10 border border-brand-lime/20 text-brand-lime px-2 py-0.5 rounded-full font-bold">LVL 4 Hoop Star</span>
                        </div>
                    </div>
                </div>

                <div class="grid grid-cols-2 gap-3">
                    <div class="bg-zinc-900 border border-zinc-800 p-4 rounded-2xl">
                        <p class="text-xs text-zinc-500 font-bold uppercase tracking-wider">Booked Sessions</p>
                        <p class="text-3xl font-bold display-font text-white mt-1" id="stat-sessions">0</p>
                    </div>
                    <div class="bg-zinc-900 border border-zinc-800 p-4 rounded-2xl">
                        <p class="text-xs text-zinc-500 font-bold uppercase tracking-wider">Open Runs Joined</p>
                        <p class="text-3xl font-bold display-font text-white mt-1" id="stat-runs">1</p>
                    </div>
                </div>

                <div>
                    <h3 class="text-sm font-semibold text-zinc-300 uppercase tracking-wider mb-3">Your Bookings & Events</h3>
                    <div class="space-y-3" id="active-bookings-list">
                        <!-- Loaded dynamically -->
                    </div>
                </div>
            </div>

        </div>

        <!-- CREATE RUN MODAL -->
        <div id="create-run-modal" class="absolute inset-x-0 bottom-0 top-0 bg-brand-dark/95 backdrop-blur-sm hidden flex-col justify-end z-40 transition-all">
            <div class="bg-zinc-900 border-t border-zinc-800 rounded-t-[32px] p-6 space-y-4 shadow-[0_-10px_30px_rgba(0,0,0,0.5)]">
                <div class="flex justify-between items-center border-b border-zinc-800 pb-3">
                    <h3 class="text-lg font-bold display-font text-white">Create New Open Run</h3>
                    <button onclick="closeCreateRunModal()" class="w-8 h-8 rounded-full bg-zinc-800 hover:bg-zinc-700 flex items-center justify-center text-zinc-400">
                        <i class="fa-solid fa-times"></i>
                    </button>
                </div>

                <div class="space-y-3 text-sm">
                    <div>
                        <label class="block text-xs font-semibold text-zinc-400 mb-1">Match Title</label>
                        <input type="text" id="run-title" placeholder="e.g., Friday Evening 3v3 Clash" class="w-full bg-brand-dark border border-zinc-800 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-brand-lime">
                    </div>
                    <div class="grid grid-cols-2 gap-3">
                        <div>
                            <label class="block text-xs font-semibold text-zinc-400 mb-1">Level Group</label>
                            <select id="run-skill" class="w-full bg-brand-dark border border-zinc-800 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-brand-lime">
                                <option value="All Levels">All Levels</option>
                                <option value="Beginner">Beginner Friendly</option>
                                <option value="Intermediate">Intermediate Only</option>
                                <option value="Expert">Advanced / Pro</option>
                            </select>
                        </div>
                        <div>
                            <label class="block text-xs font-semibold text-zinc-400 mb-1">Arena Location</label>
                            <select id="run-court" class="w-full bg-brand-dark border border-zinc-800 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-brand-lime">
                                <option value="Court A (Full-size)">Court A (Full)</option>
                                <option value="Court B (Half-size)">Court B (Half)</option>
                                <option value="Shooting Machine Cage">Machine Cage</option>
                            </select>
                        </div>
                    </div>
                    <div class="grid grid-cols-2 gap-3">
                        <div>
                            <label class="block text-xs font-semibold text-zinc-400 mb-1">Date</label>
                            <input type="date" id="run-date" class="w-full bg-brand-dark border border-zinc-800 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-brand-lime">
                        </div>
                        <div>
                            <label class="block text-xs font-semibold text-zinc-400 mb-1">Time</label>
                            <input type="time" id="run-time" value="18:00" class="w-full bg-brand-dark border border-zinc-800 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-brand-lime">
                        </div>
                    </div>
                </div>

                <button onclick="submitNewRun()" class="w-full bg-brand-lime text-brand-dark py-3.5 rounded-xl font-bold display-font transition-all mt-4 hover:bg-white">
                    PUBLISH & RECRUIT PLAYERS
                </button>
            </div>
        </div>

        <!-- BOTTOM TAB BAR -->
        <div class="absolute bottom-0 inset-x-0 bg-brand-dark/95 backdrop-blur-md border-t border-zinc-800 px-6 py-4 flex justify-between items-center z-30">
            <button onclick="switchTab('booking')" id="nav-booking" class="flex flex-col items-center gap-1 text-zinc-500 hover:text-zinc-300 focus:outline-none nav-active transition-all">
                <i class="fa-solid fa-calendar-days text-xl"></i>
                <span class="text-[10px] font-semibold">Book Court</span>
            </button>
            <button onclick="switchTab('community')" id="nav-community" class="flex flex-col items-center gap-1 text-zinc-500 hover:text-zinc-300 focus:outline-none transition-all">
                <i class="fa-solid fa-users text-xl"></i>
                <span class="text-[10px] font-semibold">Open Runs</span>
            </button>
            <button onclick="switchTab('ai')" id="nav-ai" class="flex flex-col items-center gap-1 text-zinc-500 hover:text-zinc-300 focus:outline-none transition-all">
                <i class="fa-solid fa-robot text-xl"></i>
                <span class="text-[10px] font-semibold">HubBot AI</span>
            </button>
            <button onclick="switchTab('profile')" id="nav-profile" class="flex flex-col items-center gap-1 text-zinc-500 hover:text-zinc-300 focus:outline-none transition-all">
                <i class="fa-solid fa-user-gear text-xl"></i>
                <span class="text-[10px] font-semibold">Profile</span>
            </button>
        </div>

    </div>

    <!-- MAIN APP JAVASCRIPT STATE AND INTERACTIONS -->
    <script>
        const state = {
            courts: [
                { id: 'c1', name: 'Court A (Full-size)', desc: 'Premium wood floor with official rims', price: '45€/hr', icon: 'fa-basketball' },
                { id: 'c2', name: 'Court B (Half-size)', desc: 'Optimized for 3v3 training and shooting', price: '25€/hr', icon: 'fa-vector-square' },
                { id: 'c3', name: 'Shooting Cage', desc: 'Precision machine with auto rebounders', price: '15€/hr', icon: 'fa-bullseye' }
            ],
            selectedCourt: 'c1',
            selectedDate: '',
            selectedSlot: '',
            bookings: [],
            communityRuns: [
                {
                    id: 'r1',
                    title: 'Hochschule Aalen Court Clash',
                    skill: 'Intermediate Only',
                    court: 'Court A (Full-size)',
                    time: 'Monday, 18:30',
                    spots: 10,
                    joined: 7,
                    host: 'Tejas Rajguru',
                    hostImg: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&q=80&w=100'
                },
                {
                    id: 'r2',
                    title: 'Casual Weekend Runs',
                    skill: 'All Levels Welcomed',
                    court: 'Court B (Half-size)',
                    time: 'Saturday, 15:00',
                    spots: 6,
                    joined: 2,
                    host: 'Dhairy Trivedi',
                    hostImg: 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&q=80&w=100'
                }
            ]
        };

        window.onload = function() {
            initDateSlider();
            renderCourts();
            renderRuns();
            renderActiveBookings();
            updateDashboardStats();
        };

        function switchTab(tabName) {
            document.querySelectorAll('.tab-content').forEach(el => el.classList.add('hidden'));
            document.getElementById(`tab-${tabName}`).classList.remove('hidden');

            document.querySelectorAll('[id^="nav-"]').forEach(el => el.classList.remove('nav-active'));
            document.getElementById(`nav-${tabName}`).classList.add('nav-active');
        }

        function initDateSlider() {
            const dateSlider = document.getElementById('date-slider');
            dateSlider.innerHTML = '';
            const weekdays = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
            const today = new Date();
            
            for (let i = 0; i < 7; i++) {
                const futureDate = new Date();
                futureDate.setDate(today.getDate() + i);
                
                const dayName = weekdays[futureDate.getDay()];
                const dayNum = futureDate.getDate();
                const fullDateStr = futureDate.toISOString().split('T')[0];
                
                if (i === 0) state.selectedDate = fullDateStr;
                
                const isSelected = i === 0;
                const activeClasses = isSelected ? 'bg-brand-lime text-brand-dark border-brand-lime' : 'bg-zinc-900 border-zinc-800 text-zinc-400';
                
                dateSlider.innerHTML += `
                    <button onclick="selectDate('${fullDateStr}', this)" class="date-btn flex flex-col items-center justify-center p-3 rounded-2xl min-w-[65px] border transition-all ${activeClasses}">
                        <span class="text-[10px] font-bold uppercase tracking-wider">${dayName}</span>
                        <span class="text-lg font-bold display-font mt-1">${dayNum}</span>
                    </button>
                `;
            }
            renderTimeSlots();
        }

        function selectDate(dateStr, btnElement) {
            state.selectedDate = dateStr;
            document.querySelectorAll('.date-btn').forEach(btn => {
                btn.className = "date-btn flex flex-col items-center justify-center p-3 rounded-2xl min-w-[65px] border transition-all bg-zinc-900 border-zinc-800 text-zinc-400";
            });
            btnElement.className = "date-btn flex flex-col items-center justify-center p-3 rounded-2xl min-w-[65px] border transition-all bg-brand-lime text-brand-dark border-brand-lime";
            renderTimeSlots();
        }

        function renderCourts() {
            const container = document.getElementById('courts-grid');
            container.innerHTML = '';
            
            state.courts.forEach(court => {
                const isSelected = court.id === state.selectedCourt;
                const selectedBorder = isSelected ? 'border-brand-lime bg-brand-lime/5' : 'border-zinc-800 bg-zinc-900/40';
                const iconBg = isSelected ? 'bg-brand-lime text-brand-dark' : 'bg-zinc-800 text-zinc-400';
                
                container.innerHTML += `
                    <div onclick="selectCourt('${court.id}')" class="p-4 border rounded-2xl cursor-pointer transition-all hover:border-zinc-600 ${selectedBorder}">
                        <div class="flex justify-between items-start mb-2">
                            <div class="w-10 h-10 rounded-xl ${iconBg} flex items-center justify-center text-sm">
                                <i class="fa-solid ${court.icon}"></i>
                            </div>
                            <span class="text-xs font-bold text-brand-lime bg-brand-lime/10 px-2 py-0.5 rounded-full">${court.price}</span>
                        </div>
                        <h4 class="text-sm font-bold text-white">${court.name}</h4>
                        <p class="text-[10px] text-zinc-500 mt-1 leading-tight">${court.desc}</p>
                    </div>
                `;
            });
        }

        function selectCourt(courtId) {
            state.selectedCourt = courtId;
            renderCourts();
            renderTimeSlots();
        }

        function renderTimeSlots() {
            const container = document.getElementById('time-grid');
            container.innerHTML = '';
            
            const slots = [
                { time: '16:00', label: 'Afternoon' },
                { time: '17:00', label: 'Prime Slot' },
                { time: '18:00', label: 'Prime Slot' },
                { time: '19:00', label: 'Peak Hour' },
                { time: '20:00', label: 'Peak Hour' },
                { time: '21:00', label: 'Late Run' }
            ];
            
            slots.forEach((slot, index) => {
                const isPreBooked = (index === 0 || index === 4) && (state.selectedCourt === 'c1');
                const isSelected = state.selectedSlot === slot.time;
                
                let buttonStyle = "bg-zinc-900 border-zinc-800 text-zinc-400 hover:border-zinc-600";
                let badgeStyle = "bg-zinc-800 text-zinc-500";
                let status = slot.label;
                let clickAction = `onclick="selectTimeSlot('${slot.time}')"`;
                
                if (isPreBooked) {
                    buttonStyle = "bg-zinc-950 border-zinc-900 text-zinc-700 cursor-not-allowed opacity-50";
                    badgeStyle = "bg-red-500/10 text-red-400 border border-red-500/20";
                    status = "Reserved";
                    clickAction = "";
                } else if (isSelected) {
                    buttonStyle = "bg-brand-lime text-brand-dark border-brand-lime shadow-md";
                    badgeStyle = "bg-brand-dark text-brand-lime font-bold";
                }
                
                container.innerHTML += `
                    <button ${clickAction} class="p-3 border rounded-xl flex flex-col items-center justify-center transition-all ${buttonStyle}">
                        <span class="text-sm font-bold display-font">${slot.time}</span>
                        <span class="text-[8px] uppercase tracking-wider px-1.5 py-0.5 rounded-full mt-1.5 ${badgeStyle}">${status}</span>
                    </button>
                `;
            });
        }

        function selectTimeSlot(slotTime) {
            state.selectedSlot = slotTime;
            renderTimeSlots();
        }

        function confirmBooking() {
            if (!state.selectedDate) {
                showToast("Please choose a date first!", true);
                return;
            }
            if (!state.selectedSlot) {
                showToast("Please select a timeslot!", true);
                return;
            }
            
            const targetCourt = state.courts.find(c => c.id === state.selectedCourt);
            
            const bookingRecord = {
                id: 'b-' + Date.now(),
                type: 'court',
                title: targetCourt.name,
                meta: `${state.selectedDate} at ${state.selectedSlot}`,
                details: 'Booking Confirmed • Paid',
                icon: 'fa-receipt'
            };
            
            state.bookings.unshift(bookingRecord);
            showToast(`Success! Booked ${targetCourt.name} at ${state.selectedSlot}!`);
            state.selectedSlot = '';
            
            renderTimeSlots();
            renderActiveBookings();
            updateDashboardStats();
            
            setTimeout(() => {
                switchTab('profile');
            }, 1200);
        }

        function renderRuns() {
            const container = document.getElementById('runs-list');
            container.innerHTML = '';
            
            state.communityRuns.forEach(run => {
                container.innerHTML += `
                    <div class="bg-zinc-900 border border-zinc-800 rounded-2xl p-4 flex flex-col justify-between space-y-3">
                        <div class="flex justify-between items-start">
                            <div>
                                <span class="text-[9px] uppercase tracking-widest font-bold bg-brand-lime/10 text-brand-lime px-2.5 py-1 rounded-full border border-brand-lime/20">${run.skill}</span>
                                <h4 class="text-base font-bold display-font text-white mt-2">${run.title}</h4>
                                <p class="text-xs text-zinc-500 mt-1"><i class="fa-solid fa-map-marker-alt mr-1"></i> ${run.court}</p>
                            </div>
                            <span class="text-xs font-bold text-zinc-400 bg-zinc-950 px-2.5 py-1.5 rounded-xl border border-zinc-800">${run.time}</span>
                        </div>
                        
                        <div class="flex justify-between items-center pt-3 border-t border-zinc-800">
                            <div class="flex items-center gap-2">
                                <img src="${run.hostImg}" alt="Host photo" class="w-6 h-6 rounded-full object-cover">
                                <span class="text-xs text-zinc-400">Host: <strong class="text-zinc-200">${run.host}</strong></span>
                            </div>
                            <div class="flex items-center gap-3">
                                <span class="text-xs text-zinc-400">${run.joined}/${run.spots} joined</span>
                                <button onclick="joinOpenRun('${run.id}')" class="px-4 py-2 rounded-xl text-xs font-bold bg-brand-lime text-brand-dark transition-all hover:bg-white active:scale-95">
                                    Join Play
                                </button>
                            </div>
                        </div>
                    </div>
                `;
            });
        }

        function joinOpenRun(runId) {
            const run = state.communityRuns.find(r => r.id === runId);
            if (run.joined >= run.spots) {
                showToast("This run is fully booked!", true);
                return;
            }
            
            run.joined++;
            showToast(`Joined: "${run.title}"!`);
            
            const bookingRecord = {
                id: 'b-' + Date.now(),
                type: 'run',
                title: run.title,
                meta: `${run.time} • ${run.court}`,
                details: 'Joined Community Match',
                icon: 'fa-users'
            };
            
            state.bookings.unshift(bookingRecord);
            renderRuns();
            renderActiveBookings();
            updateDashboardStats();
        }

        function openCreateRunModal() {
            document.getElementById('create-run-modal').classList.remove('hidden');
            document.getElementById('create-run-modal').classList.add('flex');
            document.getElementById('run-date').value = new Date().toISOString().split('T')[0];
        }

        function closeCreateRunModal() {
            document.getElementById('create-run-modal').classList.add('hidden');
            document.getElementById('create-run-modal').classList.remove('flex');
        }

        function submitNewRun() {
            const title = document.getElementById('run-title').value.trim();
            const skill = document.getElementById('run-skill').value;
            const court = document.getElementById('run-court').value;
            const dateVal = document.getElementById('run-date').value;
            const timeVal = document.getElementById('run-time').value;
            
            if (!title) {
                showToast("Please enter a match title!", true);
                return;
            }
            
            const friendlyDate = new Date(dateVal).toLocaleDateString('en-US', { weekday: 'short', month: 'numeric', day: 'numeric' });
            
            const newRun = {
                id: 'r-' + Date.now(),
                title: title,
                skill: skill,
                court: court,
                time: `${friendlyDate}, ${timeVal}`,
                spots: 10,
                joined: 1,
                host: 'Laith Alsabbagh',
                hostImg: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&q=80&w=100'
            };
            
            state.communityRuns.unshift(newRun);
            showToast("Open run created successfully!");
            document.getElementById('run-title').value = '';
            closeCreateRunModal();
            renderRuns();
        }

        function renderActiveBookings() {
            const container = document.getElementById('active-bookings-list');
            container.innerHTML = '';
            
            if (state.bookings.length === 0) {
                container.innerHTML = `
                    <div class="p-6 border border-zinc-800 border-dashed rounded-2xl text-center">
                        <i class="fa-solid fa-calendar-minus text-zinc-600 text-3xl mb-2"></i>
                        <p class="text-xs text-zinc-500">No active sessions or events found.</p>
                        <button onclick="switchTab('booking')" class="text-xs text-brand-lime font-bold mt-2 hover:underline">Book Your First Court</button>
                    </div>
                `;
                return;
            }
            
            state.bookings.forEach(booking => {
                container.innerHTML += `
                    <div class="bg-zinc-900 border border-zinc-800 rounded-2xl p-4 flex items-center gap-4">
                        <div class="w-10 h-10 rounded-xl bg-brand-lime/10 border border-brand-lime/20 text-brand-lime flex items-center justify-center text-sm">
                            <i class="fa-solid ${booking.icon}"></i>
                        </div>
                        <div class="flex-grow">
                            <h4 class="text-sm font-bold text-white">${booking.title}</h4>
                            <p class="text-xs text-zinc-400 mt-0.5">${booking.meta}</p>
                            <span class="text-[10px] text-zinc-500">${booking.details}</span>
                        </div>
                    </div>
                `;
            });
        }

        function updateDashboardStats() {
            const countCourtBookings = state.bookings.filter(b => b.type === 'court').length;
            const countJoinedRuns = state.bookings.filter(b => b.type === 'run').length;
            
            document.getElementById('stat-sessions').innerText = countCourtBookings;
            document.getElementById('stat-runs').innerText = countJoinedRuns;
        }

        async function sendChatMessage() {
            const inputField = document.getElementById('chat-input');
            const messageText = inputField.value.trim();
            if (!messageText) return;

            appendChatBubble('You', messageText, true);
            inputField.value = '';

            const loadingBubbleId = appendChatBubble('HubBot AI', '<i class="fa-solid fa-circle-notch animate-spin mr-1"></i> Strategy mode active...', false);

            try {
                const systemPrompt = "You are 'HubBot', the digital assistant for the 'Basketball Hub Aalen'. Speak concisely in 2 sentences. Focus on training routines, sport setups, or scheduling within Germany's sport landscape.";
                const response = await fetch('https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent?key=', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        contents: [{ parts: [{ text: messageText }] }],
                        systemInstruction: { parts: [{ text: systemPrompt }] }
                    })
                });

                const data = await response.json();
                const replyText = data.candidates?.[0]?.content?.parts?.[0]?.text || "Fantastic question! Let's schedule that session right away.";
                
                document.getElementById(loadingBubbleId).innerHTML = `
                    <p class="font-bold text-xs text-brand-lime mb-1"><i class="fa-solid fa-robot mr-1"></i> HubBot</p>
                    ${replyText}
                `;
            } catch (err) {
                document.getElementById(loadingBubbleId).innerHTML = `
                    <p class="font-bold text-xs text-brand-lime mb-1"><i class="fa-solid fa-robot mr-1"></i> HubBot</p>
                    Let's target that workout challenge! Try booking Court B or joining the open student run this Monday!
                `;
            }
        }

        function appendChatBubble(sender, content, isUser) {
            const chatBox = document.getElementById('chat-box');
            const bubbleId = 'bubble-' + Date.now();
            
            const alignmentClass = isUser ? 'self-end bg-zinc-800 text-zinc-100' : 'self-start bg-brand-lime/10 border border-brand-lime/10 text-zinc-300';
            const textStyle = isUser ? '' : 'text-zinc-300';
            
            chatBox.innerHTML += `
                <div id="${bubbleId}" class="p-3 rounded-2xl max-w-[85%] ${alignmentClass} transition-all">
                    <p class="font-bold text-xs ${isUser ? 'text-zinc-400' : 'text-brand-lime'} mb-1">
                        ${isUser ? '<i class="fa-solid fa-user mr-1"></i> You' : '<i class="fa-solid fa-robot mr-1"></i> HubBot'}
                    </p>
                    <span class="${textStyle}">${content}</span>
                </div>
            `;
            
            chatBox.scrollTop = chatBox.scrollHeight;
            return bubbleId;
        }

        function showToast(message, isError = false) {
            const toast = document.getElementById('toast-message');
            const toastText = document.getElementById('toast-text');
            toastText.innerText = message;
            
            if (isError) {
                toast.className = "absolute top-16 left-4 right-4 bg-red-500 text-white px-4 py-3 rounded-2xl shadow-xl font-semibold flex items-center gap-3 transform transition-all duration-300 z-50";
            } else {
                toast.className = "absolute top-16 left-4 right-4 bg-brand-lime text-brand-dark px-4 py-3 rounded-2xl shadow-xl font-semibold flex items-center gap-3 transform transition-all duration-300 z-50";
            }
            toast.style.transform = "translateY(0)";
            setTimeout(() => { toast.style.transform = "translateY(-125%)"; }, 3000);
        }
    </script>
</body>
</html>
"""

components.html(html_code, height=840, scrolling=True)

st.markdown("---")
st.markdown("### 🛠️ Local & Cloud Deployment Instructions")
col1, col2 = st.columns(2)

with col1:
    st.markdown("**1. Run Locally**")
    st.code("pip install streamlit\nstreamlit run app.py", language="bash")

with col2:
    st.markdown("**2. Host on Streamlit Community Cloud (Free)**")
    st.write("1. Push this `app.py` file to a public GitHub repository.")
    st.write("2. Visit [share.streamlit.io](https://share.streamlit.io) and log in with GitHub.")
    st.write("3. Click **'New app'** and select your repository & branch.")
    st.write("4. Click **'Deploy!'**—Your live, presentation-ready URL will generate in 60 seconds!")