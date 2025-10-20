import { useState } from 'react'
import { LayoutDashboard, ShoppingCart, Users, UserCircle, Briefcase, TrendingUp, Megaphone, DollarSign, Menu } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Sheet, SheetContent, SheetTrigger } from '@/components/ui/sheet'
import Dashboard from './pages/Dashboard'
import Orders from './pages/Orders'
import Staff from './pages/Staff'
import Accounts from './pages/Accounts'
import Jobs from './pages/Jobs'
import Sales from './pages/Sales'
import Advertising from './pages/Advertising'
import Costs from './pages/Costs'

function App() {
  const [currentPage, setCurrentPage] = useState('dashboard')
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false)

  const menuItems = [
    { id: 'dashboard', label: 'Dashboard', icon: LayoutDashboard },
    { id: 'orders', label: 'Orders', icon: ShoppingCart },
    { id: 'staff', label: 'Staff', icon: Users },
    { id: 'accounts', label: 'Accounts', icon: UserCircle },
    { id: 'jobs', label: 'Jobs', icon: Briefcase },
    { id: 'sales', label: 'Sales', icon: TrendingUp },
    { id: 'advertising', label: 'Advertising', icon: Megaphone },
    { id: 'costs', label: 'Costs', icon: DollarSign },
  ]

  const renderPage = () => {
    switch (currentPage) {
      case 'dashboard':
        return <Dashboard />
      case 'orders':
        return <Orders />
      case 'staff':
        return <Staff />
      case 'accounts':
        return <Accounts />
      case 'jobs':
        return <Jobs />
      case 'sales':
        return <Sales />
      case 'advertising':
        return <Advertising />
      case 'costs':
        return <Costs />
      default:
        return <Dashboard />
    }
  }

  const Sidebar = () => (
    <div className="flex flex-col h-full bg-green-900 text-white">
      <div className="p-6 border-b border-green-800">
        <h1 className="text-2xl font-bold">Salad Business</h1>
      </div>
      <nav className="flex-1 p-4">
        {menuItems.map((item) => {
          const Icon = item.icon
          return (
            <button
              key={item.id}
              onClick={() => {
                setCurrentPage(item.id)
                setMobileMenuOpen(false)
              }}
              className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg mb-2 transition-colors ${
                currentPage === item.id
                  ? 'bg-green-700 text-white'
                  : 'text-green-100 hover:bg-green-800'
              }`}
            >
              <Icon size={20} />
              <span>{item.label}</span>
            </button>
          )
        })}
      </nav>
    </div>
  )

  return (
    <div className="flex h-screen bg-gray-50">
      <aside className="hidden md:block w-64 border-r border-gray-200">
        <Sidebar />
      </aside>

      <div className="flex-1 flex flex-col overflow-hidden">
        <header className="bg-white border-b border-gray-200 p-4 flex items-center justify-between md:hidden">
          <h1 className="text-xl font-bold text-green-900">Salad Business</h1>
          <Sheet open={mobileMenuOpen} onOpenChange={setMobileMenuOpen}>
            <SheetTrigger asChild>
              <Button variant="outline" size="icon">
                <Menu size={20} />
              </Button>
            </SheetTrigger>
            <SheetContent side="left" className="p-0 w-64">
              <Sidebar />
            </SheetContent>
          </Sheet>
        </header>

        <main className="flex-1 overflow-auto p-6">
          {renderPage()}
        </main>
      </div>
    </div>
  )
}

export default App
