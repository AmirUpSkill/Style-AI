import { useState } from 'react';
import { searchProducts } from './api/searchService';

function App() {
  const [query, setQuery] = useState('black jacket from zara');
  const [isLoading, setIsLoading] = useState(false);

  const handleSearch = async () => {
    if (!query.trim()) {
      alert('Please enter a search query.');
      return;
    }
    setIsLoading(true);
    console.log(`Searching for: "${query}"`);
    try {
      const results = await searchProducts(query);
      console.log('✅ API Success! Response:', results);
      alert(`Success! Found ${results.items.length} items. Check the console.`);
    } catch (error) {
      console.error('❌ API Error:', error);
      alert('An error occurred. Check the console for details.');
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (event: React.KeyboardEvent<HTMLInputElement>) => {
    if (event.key === 'Enter') {
      handleSearch();
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900 flex flex-col items-center justify-center font-sans">
      <div className="w-full max-w-lg p-8 space-y-6">
        <h1 className="text-3xl font-bold text-center text-gray-800 dark:text-white">
          Style AI - Layer 1 Test
        </h1>
        <div className="flex items-center space-x-2">
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={handleKeyPress}
            placeholder="e.g., cargo pants"
            className="flex-grow p-3 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 dark:bg-gray-800 dark:border-gray-600 dark:text-white"
          />
          <button
            onClick={handleSearch}
            disabled={isLoading}
            className="px-6 py-3 font-semibold text-white bg-indigo-600 rounded-md shadow-sm hover:bg-indigo-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors duration-200"
          >
            {isLoading ? 'Searching...' : 'Test Search API'}
          </button>
        </div>
        <p className="text-center text-gray-500 dark:text-gray-400">
          Check the browser's developer console for the API response.
        </p>
      </div>
    </div>
  );
}

export default App;