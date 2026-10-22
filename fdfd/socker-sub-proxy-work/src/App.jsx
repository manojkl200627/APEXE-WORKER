import { useState, useEffect } from 'react';
import { io } from 'socket.io-client';

const socket = io("http://localhost:5000", {
  autoConnect: false
});

export default function App() {
  const [isConnected, setIsConnected] = useState(false);
  const [detectionData, setDetectionData] = useState(null);

  useEffect(() => {
    socket.connect();
    const handleConnect = () => setIsConnected(true);
    const handleDisconnect = () => setIsConnected(false);
    const handleProxyWork = (payload) => {
      console.log("Data received:", payload);
      setDetectionData(payload);
    };

    socket.on("connect", handleConnect);
    socket.on("disconnect", handleDisconnect);
    socket.on("proxyworkdetected", handleProxyWork);

    return () => {
      socket.off("connect", handleConnect);
      socket.off("disconnect", handleDisconnect);
      socket.off("proxyworkdetected", handleProxyWork);
      socket.disconnect();
    };
  }, []);

  return (
    <div style={{ fontFamily: 'Arial, sans-serif', padding: '20px' }}>
      <h2>Proxy Work Detection Monitor</h2>
      
      <div style={{ 
        fontWeight: 'bold', 
        marginBottom: '20px',
        color: isConnected ? 'green' : 'red' 
      }}>
        Status: {isConnected ? 'Connected to Server' : 'Disconnected'}
      </div>
      
      <h3>Latest Detection Data:</h3>
      <pre style={{ 
        background: '#f4f4f4', 
        padding: '10px', 
        borderRadius: '5px',
        minHeight: '50px'
      }}>
        {detectionData 
          ? JSON.stringify(detectionData, null, 2) 
          : 'Waiting for data...'}
      </pre>
    </div>
  );
}