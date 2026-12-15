// Dane atrapy wyszukiwarki noclegów. Cena za noc w zł.
const HOTELS = [
  { city: 'manhattan', name: 'WestHouse Hotel New York', stars: 4, price: 1180 },
  { city: 'manhattan', name: 'Pod Times Square', stars: 3, price: 520 },
  { city: 'manhattan', name: 'Hotel Hudson Line', stars: 3, price: 690 },
  { city: 'manhattan', name: 'Central Park Budget Rooms', stars: 2, price: 310 },
  { city: 'manhattan', name: 'Harlem Hostel', stars: 1, price: 180 },
  { city: 'manhattan', name: 'Chelsea Pines Inn', stars: 3, price: 610 },
  { city: 'manhattan', name: 'The Plaza Grande', stars: 5, price: 2450 },
  { city: 'manhattan', name: 'SoHo Lofts', stars: 4, price: 990 },
  { city: 'manhattan', name: 'Midtown Capsules', stars: 2, price: 260 },
  { city: 'manhattan', name: 'Broadway Stay', stars: 3, price: 480 },
  { city: 'manhattan', name: 'East Village Guesthouse', stars: 2, price: 350 },
  { city: 'manhattan', name: 'Wall Street Suites', stars: 5, price: 1890 },
  { city: 'manhattan', name: 'Tribeca House', stars: 4, price: 1320 },
  { city: 'manhattan', name: 'Upper West Side Rooms', stars: 3, price: 560 },
  { city: 'manhattan', name: 'Hell\'s Kitchen Hostel', stars: 1, price: 220 },
  { city: 'manhattan', name: 'Gramercy Park Hotel', stars: 4, price: 1050 },
  { city: 'manhattan', name: 'Lower East Side Inn', stars: 2, price: 390 },
  { city: 'manhattan', name: 'Murray Hill Residence', stars: 3, price: 740 },
  { city: 'brooklyn', name: 'Brooklyn Bridge View', stars: 3, price: 450 },
  { city: 'brooklyn', name: 'Williamsburg Lofts', stars: 4, price: 820 },
  { city: 'brooklyn', name: 'Dumbo Hostel', stars: 1, price: 150 },
];

const PRICE_RANGES = [
  { id: '0-400', label: '0 zł – 400 zł', min: 0, max: 400 },
  { id: '400-700', label: '400 zł – 700 zł', min: 400, max: 700 },
  { id: '700-1000', label: '700 zł – 1000 zł', min: 700, max: 1000 },
  { id: '1000-', label: '1000 zł +', min: 1000, max: Infinity },
];

const STAR_LABELS = { 1: '1 gwiazdka', 2: '2 gwiazdki', 3: '3 gwiazdki', 4: '4 gwiazdki', 5: '5 gwiazdek' };
