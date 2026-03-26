/**
 * Mental Health Check-In Frontend App
 * Main entry point - Integrates all components with Tailwind CSS
 */

import React from 'react'
import Analysis from './pages/Analysis'
import './styles/globals.css'

function App() {
  return (
    <div className="font-sans antialiased">
      <Analysis />
    </div>
  )
}

export default App
