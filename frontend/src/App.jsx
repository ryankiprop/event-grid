import { Routes, Route, Navigate } from 'react-router-dom'
import { AuthProvider, useAuth } from './context/AuthContext'
import ErrorBoundary from './components/ErrorBoundary'
import Login from './pages/auth/Login'
import Register from './pages/auth/Register'
import Events from './pages/public/Events'
import EventDetails from './pages/public/EventDetails'
import Navbar from './components/ui/Navbar'
import LoadingSpinner from './components/ui/LoadingSpinner'
import Dashboard from './pages/dashboard/Dashboard'
import UserDashboard from './components/dashboard/UserDashboard'
import MyEvents from './pages/dashboard/MyEvents'
import MyTickets from './pages/dashboard/MyTickets'
import ManageUsers from './pages/dashboard/ManageUsers'
import EditEvent from './pages/dashboard/EditEvent'
import EventOrders from './pages/dashboard/EventOrders'
import CreateEvent from './pages/public/CreateEvent'
import Home from './pages/public/Home'
import Checkin from './pages/dashboard/Checkin'
import OrderConfirmation from './pages/public/OrderConfirmation'
import Profile from './pages/dashboard/Profile'

function PrivateRoute ({ children, roles }) {
  const { user, authReady } = useAuth()
  if (!authReady) return <LoadingSpinner />
  if (!user) return <Navigate to='/login' replace />
  if (roles && !roles.includes(user.role)) return <Navigate to='/dashboard' replace />
  return children
}

function RoleDashboard () {
  const { user } = useAuth()
  if (user && (user.role === 'organizer' || user.role === 'admin')) {
    return <Dashboard />
  }
  return <UserDashboard />
}

export default function App () {
  return (
    <ErrorBoundary>
      <AuthProvider>
        <div className='min-h-screen flex flex-col'>
          <Navbar />
          <div className='flex-1'>
            <Routes>
              <Route path='/login' element={<Login />} />
              <Route path='/register' element={<Register />} />
              <Route path='/events' element={<Events />} />
              <Route path='/events/:id' element={<EventDetails />} />
              <Route path='/create-event' element={<PrivateRoute roles={['organizer', 'admin']}><CreateEvent /></PrivateRoute>} />
              <Route path='/dashboard' element={<PrivateRoute><RoleDashboard /></PrivateRoute>} />
              <Route path='/dashboard/my-events' element={<PrivateRoute roles={['organizer', 'admin']}><MyEvents /></PrivateRoute>} />
              <Route path='/dashboard/my-tickets' element={<PrivateRoute><MyTickets /></PrivateRoute>} />
              <Route path='/dashboard/manage-users' element={<PrivateRoute roles={['admin']}><ManageUsers /></PrivateRoute>} />
              <Route path='/dashboard/events/:id/edit' element={<PrivateRoute roles={['organizer', 'admin']}><EditEvent /></PrivateRoute>} />
              <Route path='/dashboard/events/:id/orders' element={<PrivateRoute roles={['organizer', 'admin']}><EventOrders /></PrivateRoute>} />
              <Route path='/dashboard/events/:id/checkin' element={<PrivateRoute roles={['organizer', 'admin']}><Checkin /></PrivateRoute>} />
              <Route path='/dashboard/profile' element={<PrivateRoute><Profile /></PrivateRoute>} />
              <Route path='/orders/:id/confirmation' element={<PrivateRoute><OrderConfirmation /></PrivateRoute>} />
              <Route path='/' element={<Home />} />
            </Routes>
          </div>
        </div>
      </AuthProvider>
    </ErrorBoundary>
  )
}
