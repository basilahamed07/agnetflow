Requirements Management System - Frontend
📱 Project Overview

A modern, responsive web application for managing software requirements with AI-powered extraction, duplicate detection, and real-time task tracking.

Built with React + TypeScript + Vite

🎯 What This Frontend Does
For Business Analysts (BA)

📤 Upload documents (PDF, Word, Excel) with drag-and-drop

🤖 View AI-extracted requirements in real-time

⚠️ Get duplicate warnings with similarity scores

✅ Approve/reject requirements

👥 Assign tasks to developers with AI recommendations

📊 Generate and download BRD documents

📈 View project analytics

For Developers

📋 View assigned tasks in a kanban board

▶️ Start/pause/complete tasks

📊 Update progress with percentage slider

🚫 Report blockers with descriptions

💬 Comment on requirements

⏱️ Track time spent

For Admins

📊 View comprehensive analytics dashboard

👥 Manage users and roles

📈 Monitor developer performance

🔍 Track AI extraction metrics

📉 View completion trends

🎨 Design System
Color Palette
/* Primary Colors */
--primary-blue: #2563eb      /* Main actions, links */
--primary-dark: #1e40af      /* Hover states */
--primary-light: #dbeafe     /* Backgrounds */

/* Status Colors */
--success-green: #10b981     /* Completed, approved */
--warning-yellow: #f59e0b    /* In progress, pending */
--danger-red: #ef4444        /* Blocked, rejected */
--info-blue: #3b82f6         /* Draft, info messages */

/* Neutral Colors */
--gray-50: #f9fafb          /* Page background */
--gray-100: #f3f4f6         /* Card background */
--gray-200: #e5e7eb         /* Borders */
--gray-600: #4b5563         /* Secondary text */
--gray-900: #111827         /* Primary text */

/* Semantic Colors */
--bg-primary: #ffffff
--bg-secondary: #f9fafb
--text-primary: #111827
--text-secondary: #6b7280
--border-color: #e5e7eb
Typography
/* Font Family */
font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;

/* Font Sizes */
--text-xs: 0.75rem      /* 12px - Labels, badges */
--text-sm: 0.875rem     /* 14px - Secondary text */
--text-base: 1rem       /* 16px - Body text */
--text-lg: 1.125rem     /* 18px - Subheadings */
--text-xl: 1.25rem      /* 20px - Card titles */
--text-2xl: 1.5rem      /* 24px - Page titles */
--text-3xl: 1.875rem    /* 30px - Hero text */

/* Font Weights */
--font-normal: 400
--font-medium: 500
--font-semibold: 600
--font-bold: 700
Spacing System
/* Consistent spacing scale */
--space-1: 0.25rem   /* 4px */
--space-2: 0.5rem    /* 8px */
--space-3: 0.75rem   /* 12px */
--space-4: 1rem      /* 16px */
--space-5: 1.25rem   /* 20px */
--space-6: 1.5rem    /* 24px */
--space-8: 2rem      /* 32px */
--space-10: 2.5rem   /* 40px */
--space-12: 3rem     /* 48px */
Component Styles
Buttons
/* Primary Button */
.btn-primary {
  background: #2563eb;
  color: white;
  padding: 0.5rem 1rem;
  border-radius: 0.375rem;
  font-weight: 500;
  transition: all 0.2s;
}
.btn-primary:hover {
  background: #1e40af;
  transform: translateY(-1px);
  box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}

/* Secondary Button */
.btn-secondary {
  background: white;
  color: #374151;
  border: 1px solid #d1d5db;
}

/* Danger Button */
.btn-danger {
  background: #ef4444;
  color: white;
}
Cards
.card {
  background: white;
  border-radius: 0.5rem;
  padding: 1.5rem;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  border: 1px solid #e5e7eb;
}

.card:hover {
  box-shadow: 0 4px 6px rgba(0,0,0,0.1);
  transform: translateY(-2px);
  transition: all 0.2s;
}
Badges
.badge {
  display: inline-flex;
  align-items: center;
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 500;
}

.badge-success { background: #d1fae5; color: #065f46; }
.badge-warning { background: #fef3c7; color: #92400e; }
.badge-danger { background: #fee2e2; color: #991b1b; }
.badge-info { background: #dbeafe; color: #1e40af; }
🛠️ Tech Stack
Core Framework
{
  "react": "^18.2.0",
  "react-dom": "^18.2.0",
  "typescript": "^5.2.2",
  "vite": "^5.0.0"
}
Routing & State Management
{
  "react-router-dom": "^6.20.0",      // Client-side routing
  "zustand": "^4.4.7",                // Lightweight state management
  "@tanstack/react-query": "^5.12.0" // Server state management
}
UI Components & Styling
{
  "tailwindcss": "^3.3.0",           // Utility-first CSS
  "@headlessui/react": "^1.7.17",    // Unstyled accessible components
  "@heroicons/react": "^2.1.1",      // Beautiful icons
  "framer-motion": "^10.16.16",      // Smooth animations
  "react-hot-toast": "^2.4.1",       // Toast notifications
  "react-loading-skeleton": "^3.3.1" // Loading placeholders
}
Forms & Validation
{
  "react-hook-form": "^7.49.2",      // Form handling
  "zod": "^3.22.4",                  // Schema validation
  "@hookform/resolvers": "^3.3.2"    // Form + Zod integration
}
Data Visualization
{
  "recharts": "^2.10.3",             // Charts and graphs
  "react-chartjs-2": "^5.2.0",       // Alternative charting
  "chart.js": "^4.4.1"               // Chart.js core
}
File Handling
{
  "react-dropzone": "^14.2.3",       // Drag-and-drop file upload
  "file-saver": "^2.0.5",            // Download files
  "xlsx": "^0.18.5"                  // Excel file handling
}
Date & Time
{
  "date-fns": "^3.0.0",              // Date manipulation
  "react-datepicker": "^4.21.0"      // Date picker component
}
Rich Text Editor
{
  "@tiptap/react": "^2.1.13",        // Rich text editor
  "@tiptap/starter-kit": "^2.1.13"   // Editor extensions
}
HTTP Client
{
  "axios": "^1.6.2"                  // HTTP requests
}
Utilities
{
  "clsx": "^2.0.0",                  // Conditional classnames
  "lodash": "^4.17.21",              // Utility functions
  "react-helmet-async": "^2.0.4"     // Document head management
}
📁 Project Structure
frontend/
├── public/
│   ├── favicon.ico
│   └── logo.png
│
├── src/
│   ├── api/                      # API client and endpoints
│   │   ├── client.ts            # Axios instance with interceptors
│   │   ├── auth.api.ts          # Authentication endpoints
│   │   ├── documents.api.ts     # Document upload/download
│   │   ├── requirements.api.ts  # Requirements CRUD
│   │   ├── tasks.api.ts         # Task management
│   │   ├── analytics.api.ts     # Analytics data
│   │   └── users.api.ts         # User management
│   │
│   ├── assets/                   # Static assets
│   │   ├── images/
│   │   └── icons/
│   │
│   ├── components/               # Reusable components
│   │   ├── common/              # Generic components
│   │   │   ├── Button.tsx
│   │   │   ├── Card.tsx
│   │   │   ├── Badge.tsx
│   │   │   ├── Modal.tsx
│   │   │   ├── Dropdown.tsx
│   │   │   ├── Table.tsx
│   │   │   ├── Pagination.tsx
│   │   │   ├── LoadingSpinner.tsx
│   │   │   ├── EmptyState.tsx
│   │   │   └── ErrorBoundary.tsx
│   │   │
│   │   ├── layout/              # Layout components
│   │   │   ├── Navbar.tsx
│   │   │   ├── Sidebar.tsx
│   │   │   ├── Footer.tsx
│   │   │   └── PageHeader.tsx
│   │   │
│   │   ├── auth/                # Authentication components
│   │   │   ├── LoginForm.tsx
│   │   │   ├── RegisterForm.tsx
│   │   │   └── ProtectedRoute.tsx
│   │   │
│   │   ├── documents/           # Document components
│   │   │   ├── DocumentUpload.tsx
│   │   │   ├── DocumentList.tsx
│   │   │   ├── DocumentCard.tsx
│   │   │   └── ProcessingStatus.tsx
│   │   │
│   │   ├── requirements/        # Requirement components
│   │   │   ├── RequirementList.tsx
│   │   │   ├── RequirementCard.tsx
│   │   │   ├── RequirementDetail.tsx
│   │   │   ├── RequirementForm.tsx
│   │   │   ├── DuplicateWarning.tsx
│   │   │   ├── AssignmentModal.tsx
│   │   │   └── RequirementFilters.tsx
│   │   │
│   │   ├── tasks/               # Task components
│   │   │   ├── TaskBoard.tsx    # Kanban board
│   │   │   ├── TaskCard.tsx
│   │   │   ├── TaskDetail.tsx
│   │   │   ├── ProgressSlider.tsx
│   │   │   └── BlockerForm.tsx
│   │   │
│   │   ├── analytics/           # Analytics components
│   │   │   ├── DashboardStats.tsx
│   │   │   ├── RequirementsChart.tsx
│   │   │   ├── CompletionTrend.tsx
│   │   │   ├── DeveloperPerformance.tsx
│   │   │   └── AIMetrics.tsx
│   │   │
│   │   └── users/               # User management components
│   │       ├── UserList.tsx
│   │       ├── UserForm.tsx
│   │       └── UserProfile.tsx
│   │
│   ├── hooks/                    # Custom React hooks
│   │   ├── useAuth.ts           # Authentication hook
│   │   ├── useDocuments.ts      # Document operations
│   │   ├── useRequirements.ts   # Requirement operations
│   │   ├── useTasks.ts          # Task operations
│   │   ├── useAnalytics.ts      # Analytics data
│   │   ├── useDebounce.ts       # Debounce hook
│   │   └── useLocalStorage.ts   # Local storage hook
│   │
│   ├── pages/                    # Page components
│   │   ├── auth/
│   │   │   ├── LoginPage.tsx
│   │   │   └── RegisterPage.tsx
│   │   │
│   │   ├── dashboard/
│   │   │   └── DashboardPage.tsx
│   │   │
│   │   ├── documents/
│   │   │   ├── DocumentsPage.tsx
│   │   │   └── DocumentDetailPage.tsx
│   │   │
│   │   ├── requirements/
│   │   │   ├── RequirementsPage.tsx
│   │   │   └── RequirementDetailPage.tsx
│   │   │
│   │   ├── tasks/
│   │   │   ├── MyTasksPage.tsx
│   │   │   └── TaskDetailPage.tsx
│   │   │
│   │   ├── analytics/
│   │   │   └── AnalyticsPage.tsx
│   │   │
│   │   ├── users/
│   │   │   ├── UsersPage.tsx
│   │   │   └── ProfilePage.tsx
│   │   │
│   │   └── NotFoundPage.tsx
│   │
│   ├── store/                    # Zustand stores
│   │   ├── authStore.ts         # Auth state
│   │   ├── uiStore.ts           # UI state (sidebar, modals)
│   │   └── notificationStore.ts # Notifications
│   │
│   ├── types/                    # TypeScript types
│   │   ├── auth.types.ts
│   │   ├── document.types.ts
│   │   ├── requirement.types.ts
│   │   ├── task.types.ts
│   │   ├── user.types.ts
│   │   └── api.types.ts
│   │
│   ├── utils/                    # Utility functions
│   │   ├── formatters.ts        # Date, number formatting
│   │   ├── validators.ts        # Validation helpers
│   │   ├── constants.ts         # App constants
│   │   ├── helpers.ts           # General helpers
│   │   └── downloadFile.ts      # File download helper
│   │
│   ├── styles/                   # Global styles
│   │   ├── index.css           # Tailwind imports
│   │   └── animations.css      # Custom animations
│   │
│   ├── App.tsx                   # Main app component
│   ├── main.tsx                  # Entry point
│   └── vite-env.d.ts            # Vite types
│
├── .env.example                  # Environment variables template
├── .env.development             # Development environment
├── .env.production              # Production environment
├── .eslintrc.cjs                # ESLint configuration
├── .prettierrc                  # Prettier configuration
├── index.html                   # HTML template
├── package.json                 # Dependencies
├── postcss.config.js            # PostCSS configuration
├── tailwind.config.js           # Tailwind configuration
├── tsconfig.json                # TypeScript configuration
├── tsconfig.node.json           # TypeScript for Node
├── vite.config.ts               # Vite configuration
└── README.md                    # This file
🚀 Getting Started
Prerequisites
Node.js >= 18.0.0
npm >= 9.0.0 or yarn >= 1.22.0
Installation
# Clone the repository
git clone https://github.com/your-org/requirements-management-frontend.git
cd requirements-management-frontend

# Install dependencies
npm install
# or
yarn install

# Copy environment variables
cp .env.example .env.development

# Edit .env.development and add your backend API URL
nano .env.development
Environment Variables
# .env.development
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_APP_NAME=Requirements Management System
VITE_APP_VERSION=1.0.0
VITE_ENABLE_ANALYTICS=false
# .env.production
VITE_API_BASE_URL=https://api.yourcompany.com/api/v1
VITE_APP_NAME=Requirements Management System
VITE_APP_VERSION=1.0.0
VITE_ENABLE_ANALYTICS=true
Development
# Start development server
npm run dev
# or
yarn dev

# Open browser
http://localhost:5173
Build for Production
# Build
npm run build
# or
yarn build

# Preview production build
npm run preview
# or
yarn preview
Linting & Formatting
# Run ESLint
npm run lint

# Fix ESLint errors
npm run lint:fix

# Format with Prettier
npm run format

# Type check
npm run type-check
🎨 Key Features & UI Components
1. Document Upload with Drag & Drop
// components/documents/DocumentUpload.tsx
import { useDropzone } from 'react-dropzone';
import { CloudArrowUpIcon } from '@heroicons/react/24/outline';

export function DocumentUpload() {
  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    accept: {
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
      'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': ['.xlsx']
    },
    maxSize: 50 * 1024 * 1024, // 50MB
    onDrop: handleUpload
  });

  return (
    <div
      {...getRootProps()}
      className={`
        border-2 border-dashed rounded-lg p-12 text-center cursor-pointer
        transition-colors duration-200
        ${isDragActive 
          ? 'border-blue-500 bg-blue-50' 
          : 'border-gray-300 hover:border-gray-400'
        }
      `}
    >
      <input {...getInputProps()} />
      <CloudArrowUpIcon className="w-16 h-16 mx-auto text-gray-400 mb-4" />
      <p className="text-lg font-medium text-gray-700">
        {isDragActive ? 'Drop files here' : 'Drag & drop files here'}
      </p>
      <p className="text-sm text-gray-500 mt-2">
        or click to browse (PDF, DOCX, XLSX - Max 50MB)
      </p>
    </div>
  );
}
2. Real-Time Processing Status
// components/documents/ProcessingStatus.tsx
import { CheckCircleIcon, ClockIcon, XCircleIcon } from '@heroicons/react/24/solid';

export function ProcessingStatus({ status, progress }: Props) {
  const statusConfig = {
    processing: {
      icon: ClockIcon,
      color: 'text-yellow-500',
      bgColor: 'bg-yellow-50',
      text: 'Processing...'
    },
    completed: {
      icon: CheckCircleIcon,
      color: 'text-green-500',
      bgColor: 'bg-green-50',
      text: 'Completed'
    },
    failed: {
      icon: XCircleIcon,
      color: 'text-red-500',
      bgColor: 'bg-red-50',
      text: 'Failed'
    }
  };

  const config = statusConfig[status];
  const Icon = config.icon;

  return (
    <div className={`flex items-center gap-3 p-4 rounded-lg ${config.bgColor}`}>
      <Icon className={`w-6 h-6 ${config.color}`} />
      <div className="flex-1">
        <p className={`font-medium ${config.color}`}>{config.text}</p>
        {status === 'processing' && (
          <div className="mt-2">
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div
                className="bg-yellow-500 h-2 rounded-full transition-all duration-300"
                style={{ width: `${progress}%` }}
              />
            </div>
            <p className="text-xs text-gray-600 mt-1">{progress}% complete</p>
          </div>
        )}
      </div>
    </div>
  );
}
3. Duplicate Warning Modal
// components/requirements/DuplicateWarning.tsx
import { ExclamationTriangleIcon } from '@heroicons/react/24/outline';
import { Modal } from '../common/Modal';

export function DuplicateWarning({ requirement, similarTo, onMerge, onKeep }: Props) {
  return (
    <Modal isOpen={true} onClose={onKeep} title="Possible Duplicate Detected">
      <div className="space-y-4">
        {/* Warning Header */}
        <div className="flex items-start gap-3 p-4 bg-yellow-50 rounded-lg">
          <ExclamationTriangleIcon className="w-6 h-6 text-yellow-600 flex-shrink-0" />
          <div>
            <h4 className="font-medium text-yellow-900">
              This requirement is {similarTo.similarity}% similar to an existing one
            </h4>
            <p className="text-sm text-yellow-700 mt-1">
              Review both requirements and decide whether to merge or keep separate
            </p>
          </div>
        </div>

        {/* New Requirement */}
        <div className="border border-gray-200 rounded-lg p-4">
          <p className="text-xs font-medium text-gray-500 uppercase mb-2">New Requirement</p>
          <h5 className="font-medium text-gray-900">{requirement.title}</h5>
          <p className="text-sm text-gray-600 mt-2">{requirement.description}</p>
        </div>

        {/* Similar Requirement */}
        <div className="border border-blue-200 rounded-lg p-4 bg-blue-50">
          <p className="text-xs font-medium text-blue-600 uppercase mb-2">
            Similar: {similarTo.req_number}
          </p>
          <h5 className="font-medium text-gray-900">{similarTo.title}</h5>
          <p className="text-sm text-gray-600 mt-2">{similarTo.description}</p>
          <div className="flex items-center gap-4 mt-3 text-xs text-gray-500">
            <span>Status: <span className="font-medium">{similarTo.status}</span></span>
            <span>Assigned to: <span className="font-medium">{similarTo.assigned_to}</span></span>
          </div>
        </div>

        {/* Actions */}
        <div className="flex gap-3 pt-4">
          <button
            onClick={onMerge}
            className="flex-1 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
          >
            Merge with Existing
          </button>
          <button
            onClick={onKeep}
            className="flex-1 px-4 py-2 bg-white border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50"
          >
            Keep Separate
          </button>
        </div>
      </div>
    </Modal>
  );
}
4. Kanban Task Board
// components/tasks/TaskBoard.tsx
import { DragDropContext, Droppable, Draggable } from 'react-beautiful-dnd';

export function TaskBoard() {
  const columns = {
    assigned: { title: 'To Do', color: 'gray' },
    in_progress: { title: 'In Progress', color: 'blue' },
    blocked: { title: 'Blocked', color: 'red' },
    completed: { title: 'Done', color: 'green' }
  };

  return (
    <DragDropContext onDragEnd={handleDragEnd}>
      <div className="grid grid-cols-4 gap-6">
        {Object.entries(columns).map(([status, config]) => (
          <div key={status} className="flex flex-col">
            {/* Column Header */}
            <div className="flex items-center justify-between mb-4">
              <h3 className="font-semibold text-gray-900">{config.title}</h3>
              <span className="px-2 py-1 text-xs font-medium bg-gray-100 rounded-full">
                {tasks.filter(t => t.status === status).length}
              </span>
            </div>

            {/* Droppable Column */}
            <Droppable droppableId={status}>
              {(provided, snapshot) => (
                <div
                  ref={provided.innerRef}
                  {...provided.droppableProps}
                  className={`
                    flex-1 space-y-3 p-3 rounded-lg min-h-[200px]
                    ${snapshot.isDraggingOver ? 'bg-blue-50' : 'bg-gray-50'}
                  `}
                >
                  {tasks
                    .filter(task => task.status === status)
                    .map((task, index) => (
                      <Draggable key={task.id} draggableId={String(task.id)} index={index}>
                        {(provided, snapshot) => (
                          <div
                            ref={provided.innerRef}
                            {...provided.draggableProps}
                            {...provided.dragHandleProps}
                            className={`
                              bg-white p-4 rounded-lg border shadow-sm
                              ${snapshot.isDragging ? 'shadow-lg' : ''}
                            `}
                          >
                            <TaskCard task={task} />
                          </div>
                        )}
                      </Draggable>
                    ))}
                  {provided.placeholder}
                </div>
              )}
            </Droppable>
          </div>
        ))}
      </div>
    </DragDropContext>
  );
}
5. Analytics Dashboard
// components/analytics/DashboardStats.tsx
import { ArrowUpIcon, ArrowDownIcon } from '@heroicons/react/24/solid';

export function DashboardStats({ stats }: Props) {
  const metrics = [
    {
      label: 'Total Requirements',
      value: stats.total_requirements,
      change: '+12%',
      trend: 'up',
      icon: '📋'
    },
    {
      label: 'Completed This Month',
      value: stats.completed_this_month,
      change: '+23%',
      trend: 'up',
      icon: '✅'
    },
    {
      label: 'Active Tasks',
      value: stats.active_tasks,
      change: '-5%',
      trend: 'down',
      icon: '⚡'
    },
    {
      label: 'Time Saved by AI',
      value: `${stats.time_saved_hours}h`,
      change: '+156h',
      trend: 'up',
      icon: '🤖'
    }
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      {metrics.map((metric) => (
        <div key={metric.label} className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center justify-between">
            <span className="text-3xl">{metric.icon}</span>
            <span className={`
              flex items-center gap-1 text-sm font-medium
              ${metric.trend === 'up' ? 'text-green-600' : 'text-red-600'}
            `}>
              {metric.trend === 'up' ? <ArrowUpIcon className="w-4 h-4" /> : <ArrowDownIcon className="w-4 h-4" />}
              {metric.change}
            </span>
          </div>
          <p className="text-2xl font-bold text-gray-900 mt-4">{metric.value}</p>
          <p className="text-sm text-gray-600 mt-1">{metric.label}</p>
        </div>
      ))}
    </div>
  );
}
🔐 Authentication Flow
// hooks/useAuth.ts
import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  refreshToken: () => Promise<void>;
}

export const useAuth = create<AuthState>()(
  persist(
    (set, get) => ({
      user: null,
      token: null,
      isAuthenticated: false,

      login: async (email, password) => {
        const response = await authAPI.login({ email, password });
        set({
          user: response.user,
          token: response.access_token,
          isAuthenticated: true
        });
        // Store token in axios headers
        apiClient.defaults.headers.common['Authorization'] = `Bearer ${response.access_token}`;
      },

      logout: () => {
        set({ user: null, token: null, isAuthenticated: false });
        delete apiClient.defaults.headers.common['Authorization'];
      },

      refreshToken: async () => {
        const response = await authAPI.refresh();
        set({ token: response.access_token });
        apiClient.defaults.headers.common['Authorization'] = `Bearer ${response.access_token}`;
      }
    }),
    {
      name: 'auth-storage',
      partialize: (state) => ({ token: state.token, user: state.user })
    }
  )
);
📡 API Integration
// api/client.ts
import axios from 'axios';
import { useAuth } from '../hooks/useAuth';
import toast from 'react-hot-toast';

export const apiClient = axios.create({
continue
  baseURL: import.meta.env.VITE_API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
});

// Request interceptor - Add auth token
apiClient.interceptors.request.use(
  (config) => {
    const token = useAuth.getState().token;
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor - Handle errors
apiClient.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;

    // Handle 401 - Unauthorized
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;
      
      try {
        // Try to refresh token
        await useAuth.getState().refreshToken();
        return apiClient(originalRequest);
      } catch (refreshError) {
        // Refresh failed, logout user
        useAuth.getState().logout();
        window.location.href = '/login';
        return Promise.reject(refreshError);
      }
    }

    // Handle other errors
    const message = error.response?.data?.detail || 'An error occurred';
    toast.error(message);
    
    return Promise.reject(error);
  }
);
// api/requirements.api.ts
import { apiClient } from './client';
import type { Requirement, RequirementCreate, RequirementUpdate } from '../types/requirement.types';

export const requirementsAPI = {
  // Get all requirements with filters
  getAll: async (params?: {
    project_id?: number;
    status?: string;
    priority?: string;
    assigned_to?: number;
    search?: string;
    page?: number;
    limit?: number;
  }) => {
    const response = await apiClient.get<{ total: number; items: Requirement[] }>(
      '/requirements',
      { params }
    );
    return response.data;
  },

  // Get single requirement
  getById: async (id: number) => {
    const response = await apiClient.get<Requirement>(`/requirements/${id}`);
    return response.data;
  },

  // Create requirement
  create: async (data: RequirementCreate) => {
    const response = await apiClient.post<Requirement>('/requirements', data);
    return response.data;
  },

  // Update requirement
  update: async (id: number, data: RequirementUpdate) => {
    const response = await apiClient.put<Requirement>(`/requirements/${id}`, data);
    return response.data;
  },

  // Delete requirement
  delete: async (id: number) => {
    await apiClient.delete(`/requirements/${id}`);
  },

  // Assign to developer
  assign: async (id: number, developerId: number) => {
    const response = await apiClient.post(`/requirements/${id}/assign`, {
      developer_id: developerId
    });
    return response.data;
  },

  // Get developer recommendations
  getRecommendations: async (id: number) => {
    const response = await apiClient.get(`/requirements/${id}/recommend-developers`);
    return response.data;
  },

  // Approve requirement
  approve: async (id: number) => {
    const response = await apiClient.post(`/requirements/${id}/approve`);
    return response.data;
  },

  // Reject requirement
  reject: async (id: number, reason: string) => {
    const response = await apiClient.post(`/requirements/${id}/reject`, { reason });
    return response.data;
  },

  // Add comment
  addComment: async (id: number, content: string) => {
    const response = await apiClient.post(`/requirements/${id}/comment`, { content });
    return response.data;
  },

  // Get history
  getHistory: async (id: number) => {
    const response = await apiClient.get(`/requirements/${id}/history`);
    return response.data;
  }
};
// api/documents.api.ts
import { apiClient } from './client';
import type { Document } from '../types/document.types';

export const documentsAPI = {
  // Upload document
  upload: async (file: File, projectId: number) => {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('project_id', String(projectId));

    const response = await apiClient.post<Document>('/documents/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      },
      onUploadProgress: (progressEvent) => {
        const percentCompleted = Math.round(
          (progressEvent.loaded * 100) / (progressEvent.total || 1)
        );
        console.log(`Upload progress: ${percentCompleted}%`);
      }
    });
    return response.data;
  },

  // Get all documents
  getAll: async (projectId?: number) => {
    const response = await apiClient.get<Document[]>('/documents', {
      params: { project_id: projectId }
    });
    return response.data;
  },

  // Get document by ID
  getById: async (id: number) => {
    const response = await apiClient.get<Document>(`/documents/${id}`);
    return response.data;
  },

  // Get extracted requirements
  getRequirements: async (id: number) => {
    const response = await apiClient.get(`/documents/${id}/requirements`);
    return response.data;
  },

  // Download original document
  download: async (id: number, filename: string) => {
    const response = await apiClient.get(`/documents/${id}/download`, {
      responseType: 'blob'
    });
    
    // Create download link
    const url = window.URL.createObjectURL(new Blob([response.data]));
    const link = document.createElement('a');
    link.href = url;
    link.setAttribute('download', filename);
    document.body.appendChild(link);
    link.click();
    link.remove();
  },

  // Delete document
  delete: async (id: number) => {
    await apiClient.delete(`/documents/${id}`);
  }
};
🎣 Custom Hooks
// hooks/useRequirements.ts
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { requirementsAPI } from '../api/requirements.api';
import toast from 'react-hot-toast';

export function useRequirements(filters?: any) {
  const queryClient = useQueryClient();

  // Fetch requirements
  const { data, isLoading, error } = useQuery({
    queryKey: ['requirements', filters],
    queryFn: () => requirementsAPI.getAll(filters),
    staleTime: 30000 // 30 seconds
  });

  // Create requirement
  const createMutation = useMutation({
    mutationFn: requirementsAPI.create,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['requirements'] });
      toast.success('Requirement created successfully');
    },
    onError: (error: any) => {
      toast.error(error.response?.data?.detail || 'Failed to create requirement');
    }
  });

  // Update requirement
  const updateMutation = useMutation({
    mutationFn: ({ id, data }: { id: number; data: any }) => 
      requirementsAPI.update(id, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['requirements'] });
      toast.success('Requirement updated successfully');
    }
  });

  // Delete requirement
  const deleteMutation = useMutation({
    mutationFn: requirementsAPI.delete,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['requirements'] });
      toast.success('Requirement deleted successfully');
    }
  });

  // Assign requirement
  const assignMutation = useMutation({
    mutationFn: ({ id, developerId }: { id: number; developerId: number }) =>
      requirementsAPI.assign(id, developerId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['requirements'] });
      toast.success('Requirement assigned successfully');
    }
  });

  return {
    requirements: data?.items || [],
    total: data?.total || 0,
    isLoading,
    error,
    createRequirement: createMutation.mutate,
    updateRequirement: updateMutation.mutate,
    deleteRequirement: deleteMutation.mutate,
    assignRequirement: assignMutation.mutate,
    isCreating: createMutation.isPending,
    isUpdating: updateMutation.isPending,
    isDeleting: deleteMutation.isPending
  };
}
// hooks/useDocuments.ts
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { documentsAPI } from '../api/documents.api';
import toast from 'react-hot-toast';
import { useState } from 'react';

export function useDocuments(projectId?: number) {
  const queryClient = useQueryClient();
  const [uploadProgress, setUploadProgress] = useState(0);

  // Fetch documents
  const { data: documents, isLoading } = useQuery({
    queryKey: ['documents', projectId],
    queryFn: () => documentsAPI.getAll(projectId),
    refetchInterval: (data) => {
      // Auto-refetch if any document is processing
      const hasProcessing = data?.some(doc => doc.status === 'processing');
      return hasProcessing ? 3000 : false; // Refetch every 3 seconds
    }
  });

  // Upload document
  const uploadMutation = useMutation({
    mutationFn: ({ file, projectId }: { file: File; projectId: number }) =>
      documentsAPI.upload(file, projectId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['documents'] });
      toast.success('Document uploaded successfully. Processing started...');
      setUploadProgress(0);
    },
    onError: (error: any) => {
      toast.error(error.response?.data?.detail || 'Upload failed');
      setUploadProgress(0);
    }
  });

  // Delete document
  const deleteMutation = useMutation({
    mutationFn: documentsAPI.delete,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['documents'] });
      toast.success('Document deleted successfully');
    }
  });

  return {
    documents: documents || [],
    isLoading,
    uploadDocument: uploadMutation.mutate,
    deleteDocument: deleteMutation.mutate,
    isUploading: uploadMutation.isPending,
    uploadProgress
  };
}
// hooks/useTasks.ts
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { tasksAPI } from '../api/tasks.api';
import toast from 'react-hot-toast';

export function useTasks() {
  const queryClient = useQueryClient();

  // Fetch my tasks
  const { data: tasks, isLoading } = useQuery({
    queryKey: ['my-tasks'],
    queryFn: tasksAPI.getMyTasks
  });

  // Start task
  const startMutation = useMutation({
    mutationFn: tasksAPI.start,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['my-tasks'] });
      toast.success('Task started');
    }
  });

  // Update progress
  const updateProgressMutation = useMutation({
    mutationFn: ({ id, progress, notes }: { id: number; progress: number; notes?: string }) =>
      tasksAPI.updateProgress(id, progress, notes),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['my-tasks'] });
      toast.success('Progress updated');
    }
  });

  // Complete task
  const completeMutation = useMutation({
    mutationFn: tasksAPI.complete,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['my-tasks'] });
      toast.success('Task completed! 🎉');
    }
  });

  // Report blocker
  const blockMutation = useMutation({
    mutationFn: ({ id, description }: { id: number; description: string }) =>
      tasksAPI.reportBlocker(id, description),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['my-tasks'] });
      toast.success('Blocker reported. BA has been notified.');
    }
  });

  return {
    tasks: tasks || [],
    isLoading,
    startTask: startMutation.mutate,
    updateProgress: updateProgressMutation.mutate,
    completeTask: completeMutation.mutate,
    reportBlocker: blockMutation.mutate
  };
}
📱 Page Examples
Dashboard Page
// pages/dashboard/DashboardPage.tsx
import { useAuth } from '../../hooks/useAuth';
import { useAnalytics } from '../../hooks/useAnalytics';
import { DashboardStats } from '../../components/analytics/DashboardStats';
import { RequirementsChart } from '../../components/analytics/RequirementsChart';
import { CompletionTrend } from '../../components/analytics/CompletionTrend';
import { RecentActivity } from '../../components/dashboard/RecentActivity';

export function DashboardPage() {
  const { user } = useAuth();
  const { data: analytics, isLoading } = useAnalytics();

  if (isLoading) {
    return <LoadingSpinner />;
  }

  return (
    <div className="space-y-6">
      {/* Welcome Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900">
          Welcome back, {user?.full_name}! 👋
        </h1>
        <p className="text-gray-600 mt-2">
          Here's what's happening with your projects today
        </p>
      </div>

      {/* Stats Cards */}
      <DashboardStats stats={analytics.stats} />

      {/* Charts Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <RequirementsChart data={analytics.requirements_by_status} />
        <CompletionTrend data={analytics.completion_trend} />
      </div>

      {/* Recent Activity */}
      <RecentActivity activities={analytics.recent_activities} />
    </div>
  );
}
Requirements Page
// pages/requirements/RequirementsPage.tsx
import { useState } from 'react';
import { useRequirements } from '../../hooks/useRequirements';
import { RequirementList } from '../../components/requirements/RequirementList';
import { RequirementFilters } from '../../components/requirements/RequirementFilters';
import { RequirementForm } from '../../components/requirements/RequirementForm';
import { Button } from '../../components/common/Button';
import { Modal } from '../../components/common/Modal';
import { PlusIcon } from '@heroicons/react/24/outline';

export function RequirementsPage() {
  const [filters, setFilters] = useState({});
  const [isCreateModalOpen, setIsCreateModalOpen] = useState(false);
  
  const { requirements, total, isLoading, createRequirement } = useRequirements(filters);

  const handleCreate = async (data: any) => {
    await createRequirement(data);
    setIsCreateModalOpen(false);
  };

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Requirements</h1>
          <p className="text-gray-600 mt-2">
            Manage and track all project requirements
          </p>
        </div>
        <Button
          onClick={() => setIsCreateModalOpen(true)}
          icon={<PlusIcon className="w-5 h-5" />}
        >
          Create Requirement
        </Button>
      </div>

      {/* Filters */}
      <RequirementFilters filters={filters} onChange={setFilters} />

      {/* Requirements List */}
      {isLoading ? (
        <LoadingSpinner />
      ) : (
        <RequirementList requirements={requirements} total={total} />
      )}

      {/* Create Modal */}
      <Modal
        isOpen={isCreateModalOpen}
        onClose={() => setIsCreateModalOpen(false)}
        title="Create New Requirement"
      >
        <RequirementForm onSubmit={handleCreate} />
      </Modal>
    </div>
  );
}
My Tasks Page (Developer)
// pages/tasks/MyTasksPage.tsx
import { useTasks } from '../../hooks/useTasks';
import { TaskBoard } from '../../components/tasks/TaskBoard';
import { TaskFilters } from '../../components/tasks/TaskFilters';
import { useState } from 'react';

export function MyTasksPage() {
  const { tasks, isLoading, startTask, updateProgress, completeTask, reportBlocker } = useTasks();
  const [filters, setFilters] = useState({ status: 'all' });

  const filteredTasks = filters.status === 'all' 
    ? tasks 
    : tasks.filter(t => t.status === filters.status);

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900">My Tasks</h1>
        <p className="text-gray-600 mt-2">
          Track and manage your assigned requirements
        </p>
      </div>

      {/* Task Stats */}
      <div className="grid grid-cols-4 gap-4">
        <StatCard
          label="Assigned"
          value={tasks.filter(t => t.status === 'assigned').length}
          color="gray"
        />
        <StatCard
          label="In Progress"
          value={tasks.filter(t => t.status === 'in_progress').length}
          color="blue"
        />
        <StatCard
          label="Blocked"
          value={tasks.filter(t => t.status === 'blocked').length}
          color="red"
        />
        <StatCard
          label="Completed"
          value={tasks.filter(t => t.status === 'completed').length}
          color="green"
        />
      </div>

      {/* Filters */}
      <TaskFilters filters={filters} onChange={setFilters} />

      {/* Kanban Board */}
      {isLoading ? (
        <LoadingSpinner />
      ) : (
        <TaskBoard
          tasks={filteredTasks}
          onStart={startTask}
          onUpdateProgress={updateProgress}
          onComplete={completeTask}
          onReportBlocker={reportBlocker}
        />
      )}
    </div>
  );
}
🎨 Tailwind Configuration
// tailwind.config.js
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#eff6ff',
          100: '#dbeafe',
          200: '#bfdbfe',
          300: '#93c5fd',
          400: '#60a5fa',
          500: '#3b82f6',
          600: '#2563eb',
          700: '#1d4ed8',
          800: '#1e40af',
          900: '#1e3a8a',
        },
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      animation: {
        'fade-in': 'fadeIn 0.3s ease-in-out',
        'slide-up': 'slideUp 0.3s ease-out',
        'slide-down': 'slideDown 0.3s ease-out',
        'scale-in': 'scaleIn 0.2s ease-out',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        slideUp: {
          '0%': { transform: 'translateY(10px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        slideDown: {
          '0%': { transform: 'translateY(-10px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        scaleIn: {
          '0%': { transform: 'scale(0.95)', opacity: '0' },
          '100%': { transform: 'scale(1)', opacity: '1' },
        },
      },
    },
  },
  plugins: [
    require('@tailwindcss/forms'),
    require('@tailwindcss/typography'),
  ],
}
🧪 Testing
# Install testing dependencies
npm install -D vitest @testing-library/react @testing-library/jest-dom @testing-library/user-event
// src/components/common/__tests__/Button.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import { Button } from '../Button';

describe('Button', () => {
  it('renders button with text', () => {
    render(<Button>Click me</Button>);
    expect(screen.getByText('Click me')).toBeInTheDocument();
  });

  it('calls onClick when clicked', () => {
    const handleClick = vi.fn();
    render(<Button onClick={handleClick}>Click me</Button>);
    
    fireEvent.click(screen.getByText('Click me'));
    expect(handleClick).toHaveBeenCalledTimes(1);
  });

  it('is disabled when disabled prop is true', () => {
    render(<Button disabled>Click me</Button>);
    expect(screen.getByText('Click me')).toBeDisabled();
  });
});
📦 Build & Deployment
Build for Production
# Build
npm run build

# Output directory: dist/
# Files are optimized and minified
Deploy to Vercel
# Install Vercel CLI
npm install -g vercel

# Deploy
vercel

# Production deployment
vercel --prod
Deploy to Netlify
# Install Netlify CLI
npm install -g netlify-cli

# Deploy
netlify deploy

# Production deployment
netlify deploy --prod
Docker Deployment
# Dockerfile
FROM node:18-alpine as build

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
# nginx.conf
server {
    listen 80;
    server_name _;
    root /usr/share/nginx/html;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://backend:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
🔧 Development Tips
Hot Module Replacement (HMR)
// Vite automatically handles HMR
// Changes reflect instantly without full page reload
Environment Variables
// Access env variables
const apiUrl = import.meta.env.VITE_API_BASE_URL;

// Type-safe env variables
interface ImportMetaEnv {
  readonly VITE_API_BASE_URL: string;
  readonly VITE_APP_NAME: string;
}
Code Splitting
// Lazy load pages for better performance
const DashboardPage = lazy(() => import('./pages/dashboard/DashboardPage'));
const RequirementsPage = lazy(() => import('./pages/requirements/RequirementsPage'));

// Use with Suspense
<Suspense fallback={<LoadingSpinner />}>
  <Routes>
    <Route path="/dashboard" element={<DashboardPage />} />
    <Route path="/requirements" element={<RequirementsPage />} />
  </Routes>
</Suspense>
📊 Performance Optimization
Image Optimization
// Use WebP format
<img src="/images/logo.webp" alt="Logo" />

// Lazy load images
<img loading="lazy" src="/images/large-image.jpg" alt="Large" />
Bundle Size Analysis
# Analyze bundle size
npm run build -- --mode analyze

# Use vite-plugin-visualizer
npm install -D rollup-plugin-visualizer
Caching Strategy
// React Query caching
const { data } = useQuery({
  queryKey: ['requirements'],
  queryFn: fetchRequirements,
  staleTime: 5 * 60 * 1000, // 5 minutes
  cacheTime: 10 * 60 * 1000, // 10 minutes
});
🎯 Summary
What This Frontend Provides

✅ Modern UI/UX - Clean, responsive design with Tailwind CSS
✅ Real-Time Updates - React Query for automatic data synchronization
✅ Drag & Drop - Easy document upload and task management
✅ Role-Based Views - Different interfaces for BA, Developer, Admin
✅ AI Integration - Display AI-extracted requirements and recommendations
✅ Duplicate Warnings - Visual alerts for similar requirements
✅ Progress Tracking - Kanban board with drag-and-drop
✅ Analytics Dashboard - Charts and metrics visualization
✅ File Downloads - BRD generation and document downloads
✅ Notifications - Toast messages and real-time alerts
✅ Type Safety - Full TypeScript support
✅ Performance - Code splitting, lazy loading, caching
✅ Accessibility - WCAG compliant components

Tech Stack Summary

Framework: React 18 + TypeScript + Vite

Styling: Tailwind CSS + Headless UI

State: Zustand + React Query

Forms: React Hook Form + Zod

Charts: Recharts

Icons: Heroicons

Animations: Framer Motion

HTTP: Axios

Routing: React Router v6

Quick Commands
# Development
npm run dev              # Start dev server (http://localhost:5173)

# Build
npm run build            # Production build
npm run preview          # Preview production build

# Code Quality
npm run lint             # Run ESLint
npm run lint:fix         # Fix ESLint errors
npm run format           # Format with Prettier
npm run type-check       # TypeScript type checking

# Testing
npm run test             # Run tests
npm run test:ui          # Run tests with UI
npm run test:coverage    # Generate coverage report