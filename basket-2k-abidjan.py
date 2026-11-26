html_content = """<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Basket 2k Abidjan — Baskets de Friperie à 2 500 FCFA | Abidjan</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: {
            sans: ['"Plus Jakarta Sans"', 'sans-serif'],
          },
          colors: {
            brand: {
              50: '#eff6ff',
              100: '#dbeafe',
              200: '#bfdbfe',
              500: '#2563eb',
              600: '#1d4ed8',
              700: '#1e40af',
              900: '#1e3a8a',
            }
          }
        }
      }
    }
  </script>
  <style>
    body {
      background-color: #f8fafc;
      color: #0f172a;
    }
    .no-scrollbar::-webkit-scrollbar {
      display: none;
    }
    .no-scrollbar {
      -ms-overflow-style: none;
      scrollbar-width: none;
    }
  </style>
</head>
<body class="min-h-screen flex flex-col">

  <!-- Top Info Banner -->
  <div class="bg-blue-800 text-white text-xs sm:text-sm py-2 px-4 text-center font-medium">
    Toutes les paires à <span class="font-extrabold underline">2 500 FCFA</span> • Livraison Abidjan 1 000 F (Bingerville, Anyama, Grand-Bassam : 1 500 F)
  </div>

  <!-- Header -->
  <header class="sticky top-0 z-40 bg-white/95 backdrop-blur border-b border-blue-100 shadow-sm">
    <div class="max-w-7xl mx-auto px-3 sm:px-6 py-3 flex items-center justify-between gap-2">
      <!-- Brand Logo -->
      <div class="flex items-center gap-2.5 cursor-pointer" onclick="switchTab('boutique')">
        <div class="w-10 h-10 rounded-xl bg-blue-600 text-white flex items-center justify-center font-extrabold text-lg shadow-md shadow-blue-600/20">
          2k
        </div>
        <div>
          <h1 class="text-lg sm:text-xl font-extrabold text-blue-950 tracking-tight leading-none">
            Basket <span class="text-blue-600">2k</span> Abidjan
          </h1>
          <p class="text-[11px] text-slate-500 font-medium">Friperie Premium • Abidjan</p>
        </div>
      </div>

      <!-- Navigation & Actions -->
      <div class="flex items-center gap-1.5 sm:gap-3">
        <button
          id="nav-boutique"
          onclick="switchTab('boutique')"
          class="px-3 py-2 rounded-xl text-xs sm:text-sm font-bold bg-blue-600 text-white transition"
        >
          Boutique
        </button>

        <button
          id="nav-commandes"
          onclick="switchTab('commandes')"
          class="relative px-3 py-2 rounded-xl text-xs sm:text-sm font-bold bg-blue-50 text-blue-700 hover:bg-blue-100 transition flex items-center gap-1.5"
        >
          <span>Espace Commandes</span>
          <span id="orders-badge" class="bg-blue-600 text-white text-[11px] font-extrabold px-1.5 py-0.5 rounded-full">0</span>
        </button>

        <button
          onclick="openCart()"
          class="relative p-2.5 rounded-xl bg-blue-900 text-white hover:bg-blue-800 transition shadow-sm"
          aria-label="Panier"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"></path>
          </svg>
          <span id="cart-count" class="absolute -top-1.5 -right-1.5 bg-blue-500 border-2 border-white text-white text-[11px] font-extrabold w-5 h-5 rounded-full flex items-center justify-center">
            0
          </span>
        </button>
      </div>
    </div>
  </header>

  <!-- Main Content -->
  <main class="flex-1 max-w-7xl w-full mx-auto px-3 sm:px-6 py-5">

    <!-- SECTION 1: BOUTIQUE -->
    <section id="view-boutique">
      <!-- Hero Card -->
      <div class="bg-gradient-to-r from-blue-700 via-blue-600 to-blue-500 rounded-2xl p-5 sm:p-7 text-white mb-6 shadow-lg shadow-blue-600/15 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <span class="inline-block bg-white/20 backdrop-blur text-white text-xs font-bold px-3 py-1 rounded-full mb-2">
            Arrivage Friperie Premier Choix
          </span>
          <h2 class="text-2xl sm:text-3xl font-extrabold tracking-tight">
            Toutes les baskets à 2 500 FCFA
          </h2>
          <p class="text-blue-100 text-xs sm:text-sm mt-1 max-w-xl">
            Pointures disponibles du <strong class="text-white">37 au 44</strong>. Validez votre commande avec un dépôt de <strong class="text-white">1 000 FCFA</strong> et payez le reste à la livraison !
          </p>
        </div>
        <div class="flex flex-wrap gap-2 shrink-0">
          <a
            id="hero-whatsapp-btn"
            href="#"
            target="_blank"
            class="inline-flex items-center justify-center gap-2 bg-white text-blue-700 hover:bg-blue-50 font-extrabold text-xs sm:text-sm px-4 py-3 rounded-xl shadow transition whitespace-nowrap"
          >
            <svg class="w-4 h-4 text-green-600 shrink-0" fill="currentColor" viewBox="0 0 24 24">
              <path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.006c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86s.274.072.376-.043c.101-.116.433-.506.549-.68.116-.173.231-.145.39-.087s1.011.477 1.184.564.289.13.332.202c.045.072.045.419-.1.824z"/>
            </svg>
            <span>WhatsApp : 01 04 84 48 76</span>
          </a>
        </div>
      </div>

      <!-- Filter Bar -->
      <div class="bg-white p-3.5 rounded-2xl border border-blue-100 shadow-sm mb-5 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div class="flex items-center gap-2 overflow-x-auto no-scrollbar pb-1 sm:pb-0">
          <span class="text-xs font-bold text-slate-500 uppercase tracking-wider shrink-0">Pointure :</span>
          <button onclick="filterBySize('all')" data-size="all" class="size-filter-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-blue-600 text-white shrink-0">Toutes</button>
          <button onclick="filterBySize(37)" data-size="37" class="size-filter-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-blue-50 text-blue-700 hover:bg-blue-100 shrink-0">37</button>
          <button onclick="filterBySize(38)" data-size="38" class="size-filter-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-blue-50 text-blue-700 hover:bg-blue-100 shrink-0">38</button>
          <button onclick="filterBySize(39)" data-size="39" class="size-filter-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-blue-50 text-blue-700 hover:bg-blue-100 shrink-0">39</button>
          <button onclick="filterBySize(40)" data-size="40" class="size-filter-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-blue-50 text-blue-700 hover:bg-blue-100 shrink-0">40</button>
          <button onclick="filterBySize(41)" data-size="41" class="size-filter-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-blue-50 text-blue-700 hover:bg-blue-100 shrink-0">41</button>
          <button onclick="filterBySize(42)" data-size="42" class="size-filter-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-blue-50 text-blue-700 hover:bg-blue-100 shrink-0">42</button>
          <button onclick="filterBySize(43)" data-size="43" class="size-filter-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-blue-50 text-blue-700 hover:bg-blue-100 shrink-0">43</button>
          <button onclick="filterBySize(44)" data-size="44" class="size-filter-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-blue-50 text-blue-700 hover:bg-blue-100 shrink-0">44</button>
        </div>

        <div class="relative w-full sm:w-64">
          <input
            type="text"
            id="search-input"
            oninput="renderProducts()"
            placeholder="Rechercher Nike, Adidas, Jordan..."
            class="w-full pl-9 pr-3 py-2 text-xs sm:text-sm bg-slate-50 border border-blue-100 rounded-xl focus:outline-none focus:border-blue-500"
          />
          <svg class="w-4 h-4 text-slate-400 absolute left-3 top-2.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path>
          </svg>
        </div>
      </div>

      <!-- Product Grid: 2 columns on mobile (5 rows for 10 items), 4 columns on desktop -->
      <div id="products-grid" class="grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-5">
        <!-- Rendered by JS -->
      </div>
    </section>

    <!-- SECTION 2: ESPACE COMMANDES -->
    <section id="view-commandes" class="hidden">
      <div class="bg-white rounded-2xl border border-blue-100 shadow-sm p-5 sm:p-6 mb-6">
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-5 border-b border-slate-100">
          <div>
            <h2 class="text-xl sm:text-2xl font-extrabold text-blue-950">Espace Commandes Clients</h2>
            <p class="text-xs sm:text-sm text-slate-500 mt-1">
              Toutes les commandes passées par vos clients restent enregistrées ici jusqu'à ce que vous les supprimiez manuellement.
            </p>
          </div>

          <!-- Vendeur WhatsApp Setting -->
          <div class="bg-blue-50 p-3.5 rounded-xl border border-blue-200 flex flex-col sm:flex-row items-stretch sm:items-center gap-2">
            <div>
              <label class="block text-[11px] font-bold text-blue-900 uppercase">Votre numéro WhatsApp vendeur</label>
              <input
                type="text"
                id="seller-whatsapp-input"
                placeholder="Ex: 2250104844876"
                class="mt-1 w-full sm:w-48 px-3 py-1.5 text-sm font-bold bg-white border border-blue-300 rounded-lg focus:outline-none focus:border-blue-600"
              />
            </div>
            <button
              onclick="saveSellerWhatsApp()"
              class="sm:mt-4 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white text-xs font-extrabold rounded-lg transition"
            >
              Enregistrer
            </button>
          </div>
        </div>

        <!-- Stats -->
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 my-5">
          <div class="bg-blue-50/70 p-3.5 rounded-xl border border-blue-100">
            <span class="text-xs font-semibold text-slate-500">Commandes actives</span>
            <p id="stat-total-orders" class="text-xl font-extrabold text-blue-900 mt-0.5">0</p>
          </div>
          <div class="bg-blue-50/70 p-3.5 rounded-xl border border-blue-100">
            <span class="text-xs font-semibold text-slate-500">Paires commandées</span>
            <p id="stat-total-pairs" class="text-xl font-extrabold text-blue-900 mt-0.5">0</p>
          </div>
          <div class="bg-blue-50/70 p-3.5 rounded-xl border border-blue-100">
            <span class="text-xs font-semibold text-slate-500">Dépôts validation (1000F)</span>
            <p id="stat-total-deposits" class="text-xl font-extrabold text-blue-600 mt-0.5">0 FCFA</p>
          </div>
          <div class="bg-blue-50/70 p-3.5 rounded-xl border border-blue-100">
            <span class="text-xs font-semibold text-slate-500">Reste à encaisser</span>
            <p id="stat-total-remaining" class="text-xl font-extrabold text-slate-800 mt-0.5">0 FCFA</p>
          </div>
        </div>

        <!-- Orders List -->
        <div id="orders-list" class="space-y-4">
          <!-- Rendered by JS -->
        </div>
      </div>
    </section>

  </main>

  <!-- Floating WhatsApp Contact Button -->
  <a
    id="floating-whatsapp-btn"
    href="#"
    target="_blank"
    class="fixed bottom-5 right-5 z-30 flex items-center gap-2 bg-green-600 hover:bg-green-700 text-white font-bold text-xs sm:text-sm px-4 py-3 rounded-full shadow-xl transition transform hover:scale-105"
  >
    <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
      <path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.006c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86s.274.072.376-.043c.101-.116.433-.506.549-.68.116-.173.231-.145.39-.087s1.011.477 1.184.564.289.13.332.202c.045.072.045.419-.1.824z"/>
    </svg>
    <span>WhatsApp Direct</span>
  </a>

  <!-- CART & CHECKOUT DRAWER MODAL -->
  <div id="cart-modal" class="fixed inset-0 z-50 hidden bg-slate-900/60 backdrop-blur-sm flex justify-end">
    <div class="bg-white w-full max-w-md h-full flex flex-col shadow-2xl">
      <!-- Drawer Header -->
      <div class="p-4 bg-blue-600 text-white flex items-center justify-between">
        <div>
          <h3 class="font-extrabold text-lg">Mon Panier & Validation</h3>
          <p class="text-xs text-blue-100">Basket 2k Abidjan • Dépôt validation 1 000 F</p>
        </div>
        <button onclick="closeCart()" class="p-2 rounded-lg bg-blue-700 hover:bg-blue-800 text-white">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
          </svg>
        </button>
      </div>

      <!-- Drawer Body -->
      <div class="flex-1 overflow-y-auto p-4 space-y-5">
        <!-- Cart Items -->
        <div>
          <h4 class="text-xs font-extrabold uppercase tracking-wider text-slate-400 mb-2">Articles sélectionnés</h4>
          <div id="cart-items-container" class="space-y-2.5">
            <!-- Rendered by JS -->
          </div>
        </div>

        <!-- Order Form -->
        <form id="checkout-form" onsubmit="submitOrder(event)" class="space-y-3.5 pt-3 border-t border-slate-100">
          <h4 class="text-xs font-extrabold uppercase tracking-wider text-blue-700">Informations de livraison</h4>

          <div>
            <label class="block text-xs font-bold text-slate-700 mb-1">Nom & Prénom du client *</label>
            <input
              type="text"
              id="client-name"
              required
              placeholder="Ex: Kouassi Jean"
              class="w-full px-3.5 py-2.5 text-sm border border-slate-200 rounded-xl focus:outline-none focus:border-blue-600"
            />
          </div>

          <div>
            <label class="block text-xs font-bold text-slate-700 mb-1">Numéro de téléphone / WhatsApp *</label>
            <input
              type="tel"
              id="client-phone"
              required
              placeholder="Ex: 01 04 84 48 76"
              class="w-full px-3.5 py-2.5 text-sm border border-slate-200 rounded-xl focus:outline-none focus:border-blue-600"
            />
          </div>

          <div>
            <label class="block text-xs font-bold text-slate-700 mb-1">Commune de livraison (Abidjan) *</label>
            <select
              id="client-commune"
              onchange="updateCartSummary()"
              class="w-full px-3.5 py-2.5 text-sm font-semibold bg-white border border-slate-200 rounded-xl focus:outline-none focus:border-blue-600"
            >
              <option value="Abobo">Abobo — 1 000 FCFA</option>
              <option value="Adjamé">Adjamé — 1 000 FCFA</option>
              <option value="Attécoubé">Attécoubé — 1 000 FCFA</option>
              <option value="Cocody">Cocody — 1 000 FCFA</option>
              <option value="Koumassi">Koumassi — 1 000 FCFA</option>
              <option value="Marcory">Marcory — 1 000 FCFA</option>
              <option value="Plateau">Plateau — 1 000 FCFA</option>
              <option value="Port-Bouët">Port-Bouët — 1 000 FCFA</option>
              <option value="Treichville">Treichville — 1 000 FCFA</option>
              <option value="Yopougon">Yopougon — 1 000 FCFA</option>
              <option value="Songon">Songon — 1 000 FCFA</option>
              <option value="Bingerville">Bingerville — 1 500 FCFA</option>
              <option value="Anyama">Anyama — 1 500 FCFA</option>
              <option value="Grand-Bassam">Grand-Bassam — 1 500 FCFA</option>
            </select>
          </div>

          <div>
            <label class="block text-xs font-bold text-slate-700 mb-1">Précision du lieu (Quartier / Repère) *</label>
            <input
              type="text"
              id="client-landmark"
              required
              placeholder="Ex: Angré 8e tranche, près de la pharmacie"
              class="w-full px-3.5 py-2.5 text-sm border border-slate-200 rounded-xl focus:outline-none focus:border-blue-600"
            />
          </div>

          <!-- Financial Summary Box -->
          <div class="bg-blue-50 border border-blue-200 rounded-2xl p-4 space-y-2 text-sm">
            <div class="flex justify-between text-slate-600">
              <span>Sous-total baskets :</span>
              <span id="summary-subtotal" class="font-bold text-slate-900">0 FCFA</span>
            </div>
            <div class="flex justify-between text-slate-600">
              <span>Frais de livraison :</span>
              <span id="summary-delivery" class="font-bold text-slate-900">1 000 FCFA</span>
            </div>
            <div class="flex justify-between text-base font-extrabold text-blue-950 pt-2 border-t border-blue-200">
              <span>Total commande :</span>
              <span id="summary-total">0 FCFA</span>
            </div>

            <div class="mt-3 pt-2.5 border-t border-dashed border-blue-300 space-y-1.5">
              <div class="flex justify-between items-center text-blue-700 font-extrabold">
                <span>Dépôt de validation (Wave/OM) :</span>
                <span class="bg-blue-600 text-white px-2 py-0.5 rounded-md text-xs">1 000 FCFA</span>
              </div>
              <div class="flex justify-between items-center text-slate-800 font-bold text-xs sm:text-sm">
                <span>Reste à payer au livreur :</span>
                <span id="summary-remaining" class="text-blue-950 font-extrabold">0 FCFA</span>
              </div>
            </div>
          </div>

          <button
            type="submit"
            class="w-full py-3.5 bg-blue-600 hover:bg-blue-700 text-white font-extrabold text-sm rounded-xl shadow-lg shadow-blue-600/25 transition"
          >
            Valider la commande & Générer le reçu
          </button>
        </form>
      </div>
    </div>
  </div>

  <!-- RECEIPT MODAL (MOBILE MONEY STYLE FOR SCREENSHOT) -->
  <div id="receipt-modal" class="fixed inset-0 z-50 hidden bg-slate-900/75 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-white w-full max-w-sm rounded-3xl overflow-hidden shadow-2xl border border-blue-100 animate-fade-in">
      <!-- Receipt Top Header -->
      <div class="bg-gradient-to-br from-blue-700 to-blue-500 p-5 text-white text-center relative">
        <div class="w-12 h-12 bg-white text-blue-600 rounded-full flex items-center justify-center mx-auto mb-2 shadow-md">
          <svg class="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M5 13l4 4L19 7"></path>
          </svg>
        </div>
        <span class="text-[11px] uppercase tracking-widest font-bold bg-white/20 px-3 py-0.5 rounded-full">
          Reçu de Commande Officiel
        </span>
        <h3 class="text-xl font-extrabold mt-1.5">Basket 2k Abidjan</h3>
        <p id="receipt-id" class="text-xs text-blue-100 font-mono mt-0.5">REF: #B2K-0000</p>
      </div>

      <!-- Receipt Body -->
      <div class="p-5 space-y-3 text-xs sm:text-sm">
        <div class="bg-amber-50 border border-amber-200 text-amber-900 p-2.5 rounded-xl text-center text-xs font-bold">
          📸 Faites une CAPTURE D'ÉCRAN de ce reçu et envoyez-la sur WhatsApp avec votre dépôt de 1 000 FCFA pour valider la livraison.
        </div>

        <div class="space-y-1.5 border-b border-dashed border-slate-200 pb-3">
          <div class="flex justify-between">
            <span class="text-slate-500">Date & Heure :</span>
            <span id="receipt-date" class="font-bold text-slate-800">--</span>
          </div>
          <div class="flex justify-between">
            <span class="text-slate-500">Client :</span>
            <span id="receipt-client" class="font-bold text-slate-800">--</span>
          </div>
          <div class="flex justify-between">
            <span class="text-slate-500">Téléphone :</span>
            <span id="receipt-phone" class="font-bold text-slate-800">--</span>
          </div>
          <div class="flex justify-between">
            <span class="text-slate-500">Destination :</span>
            <span id="receipt-location" class="font-bold text-slate-800 text-right max-w-[180px]">--</span>
          </div>
        </div>

        <!-- Items in Receipt -->
        <div class="border-b border-dashed border-slate-200 pb-3">
          <span class="text-[11px] font-bold uppercase text-slate-400">Articles commandés</span>
          <div id="receipt-items" class="mt-1.5 space-y-1 font-semibold text-slate-800">
            <!-- JS -->
          </div>
        </div>

        <!-- Amounts -->
        <div class="space-y-1.5">
          <div class="flex justify-between text-slate-600">
            <span>Livraison (<span id="receipt-commune-name">--</span>) :</span>
            <span id="receipt-delivery" class="font-bold">1 000 FCFA</span>
          </div>
          <div class="flex justify-between font-extrabold text-slate-900">
            <span>Montant Total :</span>
            <span id="receipt-total">0 FCFA</span>
          </div>
          <div class="flex justify-between items-center bg-blue-50 p-2 rounded-lg text-blue-700 font-extrabold">
            <span>Dépôt validation à envoyer :</span>
            <span>1 000 FCFA</span>
          </div>
          <div class="flex justify-between items-center bg-slate-100 p-2 rounded-lg text-slate-900 font-extrabold">
            <span>Reste à payer au livreur :</span>
            <span id="receipt-remaining">0 FCFA</span>
          </div>
        </div>

        <!-- Receipt Actions -->
        <div class="pt-2 flex flex-col gap-2">
          <a
            id="receipt-whatsapp-send"
            href="#"
            target="_blank"
            class="w-full py-3 bg-green-600 hover:bg-green-700 text-white font-extrabold text-center text-xs sm:text-sm rounded-xl shadow transition flex items-center justify-center gap-2"
          >
            <span>Envoyer sur WhatsApp maintenant</span>
          </a>
          <button
            onclick="closeReceipt()"
            class="w-full py-2.5 bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold text-xs rounded-xl transition"
          >
            Fermer le reçu
          </button>
        </div>
      </div>
    </div>
  </div>

  <!-- Toast Notification -->
  <div id="toast" class="fixed bottom-20 left-1/2 -translate-x-1/2 z-50 hidden bg-blue-950 text-white text-xs sm:text-sm font-bold px-4 py-2.5 rounded-full shadow-lg">
    Action effectuée
  </div>

  <script>
    // --- CATALOGUE DATA (10 paires = 2 colonnes x 5 lignes sur mobile) ---
    const PRODUCTS = [
      {
        id: 1,
        name: "Nike Air Force 1 Low White",
        brand: "Nike",
        price: 2500,
        sizes: [37, 38, 39, 40, 41, 42, 43, 44],
        image: "https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?auto=format&fit=crop&w=600&q=80",
        tag: "Top Vente"
      },
      {
        id: 2,
        name: "Adidas Campus 00s Core",
        brand: "Adidas",
        price: 2500,
        sizes: [38, 39, 40, 41, 42, 43],
        image: "https://images.unsplash.com/photo-1587563871167-1ee9c731aefb?auto=format&fit=crop&w=600&q=80",
        tag: "Arrivage"
      },
      {
        id: 3,
        name: "Air Jordan 1 Retro High",
        brand: "Jordan",
        price: 2500,
        sizes: [39, 40, 41, 42, 43, 44],
        image: "https://images.unsplash.com/photo-1552346154-21d32810aba3?auto=format&fit=crop&w=600&q=80",
        tag: "Rare"
      },
      {
        id: 4,
        name: "New Balance 550 Classic",
        brand: "New Balance",
        price: 2500,
        sizes: [37, 38, 39, 40, 41, 42],
        image: "https://images.unsplash.com/photo-1539185441755-769473a23570?auto=format&fit=crop&w=600&q=80",
        tag: "Propre"
      },
      {
        id: 5,
        name: "Nike Dunk Low Panda",
        brand: "Nike",
        price: 2500,
        sizes: [37, 38, 39, 40, 41, 42, 43, 44],
        image: "https://images.unsplash.com/photo-1600185365926-3a2ce3cdb9eb?auto=format&fit=crop&w=600&q=80",
        tag: "Populaire"
      },
      {
        id: 6,
        name: "Puma Suede Classic XL",
        brand: "Puma",
        price: 2500,
        sizes: [37, 38, 39, 40, 41],
        image: "https://images.unsplash.com/photo-1608231387042-66d1773070a5?auto=format&fit=crop&w=600&q=80",
        tag: "Confort"
      },
      {
        id: 7,
        name: "Converse Chuck Taylor All Star",
        brand: "Converse",
        price: 2500,
        sizes: [37, 38, 39, 40, 41, 42, 43],
        image: "https://images.unsplash.com/photo-1607522370275-f14206abe5d3?auto=format&fit=crop&w=600&q=80",
        tag: "Indémodable"
      },
      {
        id: 8,
        name: "Vans Old Skool Black/White",
        brand: "Vans",
        price: 2500,
        sizes: [38, 39, 40, 41, 42, 43, 44],
        image: "https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?auto=format&fit=crop&w=600&q=80",
        tag: "Street"
      },
      {
        id: 9,
        name: "Nike Air Max 90 Essential",
        brand: "Nike",
        price: 2500,
        sizes: [40, 41, 42, 43, 44],
        image: "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=600&q=80",
        tag: "Sport"
      },
      {
        id: 10,
        name: "Adidas Stan Smith Clean",
        brand: "Adidas",
        price: 2500,
        sizes: [37, 38, 39, 40, 41, 42],
        image: "https://images.unsplash.com/photo-1560769629-975ec94e6a86?auto=format&fit=crop&w=600&q=80",
        tag: "Blanc Pur"
      }
    ];

    const HIGH_DELIVERY_COMMUNES = ["Bingerville", "Anyama", "Grand-Bassam"];
    const DEPOSIT_AMOUNT = 1000;

    // --- STATE ---
    let selectedSizeFilter = 'all';
    let selectedProductSizes = {}; // { productId: size }
    let cart = [];
    let orders = JSON.parse(localStorage.getItem('basket25k_orders') || '[]');
    let sellerWhatsApp = localStorage.getItem('basket25k_whatsapp') || '2250104844876';

    // Initialize default selected sizes
    PRODUCTS.forEach(p => {
      selectedProductSizes[p.id] = p.sizes[0];
    });

    // --- INIT ---
    document.addEventListener('DOMContentLoaded', () => {
      document.getElementById('seller-whatsapp-input').value = sellerWhatsApp;
      updateWhatsAppLinks();
      renderProducts();
      updateCartUI();
      renderOrders();
    });

    function formatCFA(num) {
      return num.toLocaleString('fr-FR') + ' FCFA';
    }

    function showToast(msg) {
      const toast = document.getElementById('toast');
      toast.textContent = msg;
      toast.classList.remove('hidden');
      setTimeout(() => toast.classList.add('hidden'), 2600);
    }

    // --- WHATSAPP CONFIG ---
    function saveSellerWhatsApp() {
      const raw = document.getElementById('seller-whatsapp-input').value.trim();
      let cleaned = raw.replace(/[^0-9]/g, '');
      if (cleaned.length === 10 && cleaned.startsWith('0')) {
        cleaned = '225' + cleaned;
      }
      if (cleaned.length < 10) {
        showToast('Veuillez entrer un numéro valide.');
        return;
      }
      sellerWhatsApp = cleaned;
      document.getElementById('seller-whatsapp-input').value = sellerWhatsApp;
      localStorage.setItem('basket25k_whatsapp', sellerWhatsApp);
      updateWhatsAppLinks();
      showToast('Numéro WhatsApp enregistré !');
    }

    function updateWhatsAppLinks() {
      const msg = encodeURIComponent("Bonjour Basket 2k Abidjan ! Je souhaite avoir des informations sur vos baskets disponibles.");
      const url = `https://wa.me/${sellerWhatsApp}?text=${msg}`;
      document.getElementById('hero-whatsapp-btn').href = url;
      document.getElementById('floating-whatsapp-btn').href = url;
    }

    // --- TABS ---
    function switchTab(tab) {
      const boutiqueView = document.getElementById('view-boutique');
      const commandesView = document.getElementById('view-commandes');
      const navBoutique = document.getElementById('nav-boutique');
      const navCommandes = document.getElementById('nav-commandes');

      if (tab === 'boutique') {
        boutiqueView.classList.remove('hidden');
        commandesView.classList.add('hidden');
        navBoutique.className = 'px-3 py-2 rounded-xl text-xs sm:text-sm font-bold bg-blue-600 text-white transition';
        navCommandes.className = 'relative px-3 py-2 rounded-xl text-xs sm:text-sm font-bold bg-blue-50 text-blue-700 hover:bg-blue-100 transition flex items-center gap-1.5';
      } else {
        boutiqueView.classList.add('hidden');
        commandesView.classList.remove('hidden');
        navCommandes.className = 'relative px-3 py-2 rounded-xl text-xs sm:text-sm font-bold bg-blue-600 text-white transition flex items-center gap-1.5';
        navBoutique.className = 'px-3 py-2 rounded-xl text-xs sm:text-sm font-bold bg-blue-50 text-blue-700 hover:bg-blue-100 transition';
        renderOrders();
      }
    }

    // --- FILTER & RENDER PRODUCTS ---
    function filterBySize(size) {
      selectedSizeFilter = size;
      document.querySelectorAll('.size-filter-btn').forEach(btn => {
        if (String(btn.dataset.size) === String(size)) {
          btn.className = 'size-filter-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-blue-600 text-white shrink-0';
        } else {
          btn.className = 'size-filter-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-blue-50 text-blue-700 hover:bg-blue-100 shrink-0';
        }
      });
      renderProducts();
    }

    function selectProductSize(productId, size) {
      selectedProductSizes[productId] = size;
      renderProducts();
    }

    function renderProducts() {
      const grid = document.getElementById('products-grid');
      const query = document.getElementById('search-input').value.toLowerCase().trim();

      const filtered = PRODUCTS.filter(p => {
        const matchesSize = selectedSizeFilter === 'all' || p.sizes.includes(Number(selectedSizeFilter));
        const matchesQuery = p.name.toLowerCase().includes(query) || p.brand.toLowerCase().includes(query);
        return matchesSize && matchesQuery;
      });

      if (filtered.length === 0) {
        grid.innerHTML = `
          <div class="col-span-full bg-white rounded-2xl p-8 text-center border border-blue-100">
            <p class="text-slate-600 font-bold">Aucune paire trouvée pour ce filtre.</p>
            <button onclick="filterBySize('all'); document.getElementById('search-input').value=''; renderProducts();" class="mt-3 px-4 py-2 bg-blue-600 text-white text-xs font-bold rounded-xl">
              Voir toutes les baskets
            </button>
          </div>
        `;
        return;
      }

      grid.innerHTML = filtered.map(product => {
        const currentSize = selectedProductSizes[product.id];
        return `
          <div class="bg-white rounded-2xl overflow-hidden border border-blue-100 shadow-sm hover:shadow-md transition flex flex-col">
            <!-- Image Container with Name & Price Overlay ON the image -->
            <div class="relative aspect-[4/4] w-full bg-slate-100 overflow-hidden group">
              <img
                src="${product.image}"
                alt="${product.name}"
                class="w-full h-full object-cover group-hover:scale-105 transition duration-300"
              />
              <!-- Top Badge -->
              <span class="absolute top-2.5 left-2.5 bg-white/90 backdrop-blur text-blue-800 text-[10px] sm:text-xs font-extrabold px-2.5 py-0.5 rounded-full shadow-sm">
                ${product.tag}
              </span>

              <!-- Overlay Gradient with Name & Price ON the image -->
              <div class="absolute inset-x-0 bottom-0 bg-gradient-to-t from-blue-950/95 via-blue-950/70 to-transparent p-3 pt-10 text-white">
                <h3 class="font-extrabold text-xs sm:text-sm leading-snug line-clamp-1">
                  ${product.name}
                </h3>
                <div class="flex items-center justify-between mt-1">
                  <span class="inline-block bg-blue-600 text-white text-xs sm:text-sm font-extrabold px-2 py-0.5 rounded-lg shadow">
                    ${formatCFA(product.price)}
                  </span>
                  <span class="text-[10px] text-blue-200 font-semibold">${product.brand}</span>
                </div>
              </div>
            </div>

            <!-- Size Selector & Add Button -->
            <div class="p-2.5 sm:p-3.5 flex-1 flex flex-col justify-between gap-2.5 bg-white">
              <div>
                <span class="block text-[10px] sm:text-xs font-bold text-slate-400 mb-1">Choisir pointure (37-44) :</span>
                <div class="flex flex-wrap gap-1">
                  ${product.sizes.map(s => `
                    <button
                      type="button"
                      onclick="selectProductSize(${product.id}, ${s})"
                      class="w-6 h-6 sm:w-7 sm:h-7 rounded-lg text-[11px] font-extrabold transition ${
                        currentSize === s
                          ? 'bg-blue-600 text-white shadow-sm'
                          : 'bg-blue-50 text-blue-800 hover:bg-blue-100'
                      }"
                    >
                      ${s}
                    </button>
                  `).join('')}
                </div>
              </div>

              <button
                type="button"
                onclick="addToCart(${product.id})"
                class="w-full py-2 sm:py-2.5 bg-blue-600 hover:bg-blue-700 active:scale-[0.99] text-white font-extrabold text-xs sm:text-sm rounded-xl transition flex items-center justify-center gap-1.5 shadow-sm"
              >
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path>
                </svg>
                <span>Commander (T.${currentSize})</span>
              </button>
            </div>
          </div>
        `;
      }).join('');
    }

    // --- CART LOGIC ---
    function addToCart(productId) {
      const product = PRODUCTS.find(p => p.id === productId);
      const size = selectedProductSizes[productId];
      const existingIndex = cart.findIndex(item => item.productId === productId && item.size === size);

      if (existingIndex > -1) {
        cart[existingIndex].qty += 1;
      } else {
        cart.push({
          productId: product.id,
          name: product.name,
          price: product.price,
          size: size,
          qty: 1,
          image: product.image
        });
      }

      updateCartUI();
      showToast(`${product.name} (T.${size}) ajouté au panier !`);
    }

    function updateQty(index, delta) {
      cart[index].qty += delta;
      if (cart[index].qty <= 0) {
        cart.splice(index, 1);
      }
      updateCartUI();
    }

    function getDeliveryFee(commune) {
      return HIGH_DELIVERY_COMMUNES.includes(commune) ? 1500 : 1000;
    }

    function updateCartUI() {
      const totalItems = cart.reduce((sum, item) => sum + item.qty, 0);
      document.getElementById('cart-count').textContent = totalItems;

      const container = document.getElementById('cart-items-container');
      if (cart.length === 0) {
        container.innerHTML = `
          <div class="text-center py-6 bg-slate-50 rounded-xl border border-dashed border-slate-200">
            <p class="text-xs font-bold text-slate-500">Votre panier est vide.</p>
          </div>
        `;
      } else {
        container.innerHTML = cart.map((item, idx) => `
          <div class="flex items-center justify-between gap-2.5 bg-slate-50 p-2.5 rounded-xl border border-slate-100">
            <img src="${item.image}" alt="${item.name}" class="w-12 h-12 rounded-lg object-cover shrink-0" />
            <div class="flex-1 min-w-0">
              <p class="text-xs font-extrabold text-slate-900 truncate">${item.name}</p>
              <p class="text-[11px] font-bold text-blue-600">Pointure : ${item.size} • ${formatCFA(item.price)}</p>
            </div>
            <div class="flex items-center gap-1.5">
              <button type="button" onclick="updateQty(${idx}, -1)" class="w-6 h-6 rounded-md bg-white border border-slate-200 font-bold text-slate-700">-</button>
              <span class="text-xs font-extrabold w-4 text-center">${item.qty}</span>
              <button type="button" onclick="updateQty(${idx}, 1)" class="w-6 h-6 rounded-md bg-blue-600 text-white font-bold">+</button>
            </div>
          </div>
        `).join('');
      }

      updateCartSummary();
    }

    function updateCartSummary() {
      const commune = document.getElementById('client-commune').value;
      const subtotal = cart.reduce((sum, item) => sum + (item.price * item.qty), 0);
      const delivery = subtotal > 0 ? getDeliveryFee(commune) : 0;
      const total = subtotal + delivery;
      const remaining = Math.max(0, total - DEPOSIT_AMOUNT);

      document.getElementById('summary-subtotal').textContent = formatCFA(subtotal);
      document.getElementById('summary-delivery').textContent = formatCFA(delivery);
      document.getElementById('summary-total').textContent = formatCFA(total);
      document.getElementById('summary-remaining').textContent = subtotal > 0 ? formatCFA(remaining) : '0 FCFA';
    }

    function openCart() {
      document.getElementById('cart-modal').classList.remove('hidden');
      updateCartUI();
    }

    function closeCart() {
      document.getElementById('cart-modal').classList.add('hidden');
    }

    // --- SUBMIT ORDER & GENERATE RECEIPT ---
    function submitOrder(e) {
      e.preventDefault();
      if (cart.length === 0) {
        showToast('Ajoutez au moins une basket avant de valider.');
        return;
      }

      const clientName = document.getElementById('client-name').value.trim();
      const clientPhone = document.getElementById('client-phone').value.trim();
      const commune = document.getElementById('client-commune').value;
      const landmark = document.getElementById('client-landmark').value.trim();

      const subtotal = cart.reduce((sum, item) => sum + (item.price * item.qty), 0);
      const delivery = getDeliveryFee(commune);
      const total = subtotal + delivery;
      const remaining = total - DEPOSIT_AMOUNT;

      const now = new Date();
      const formattedDate = now.toLocaleDateString('fr-FR') + ' à ' + now.toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' });
      const refId = 'B2K-' + Math.floor(1000 + Math.random() * 9000);

      const newOrder = {
        id: refId,
        date: formattedDate,
        clientName,
        clientPhone,
        commune,
        landmark,
        items: [...cart],
        subtotal,
        delivery,
        total,
        deposit: DEPOSIT_AMOUNT,
        remaining
      };

      // Save persistently to Espace Commandes
      orders.unshift(newOrder);
      localStorage.setItem('basket25k_orders', JSON.stringify(orders));
      renderOrders();

      // Clear cart & close drawer
      cart = [];
      updateCartUI();
      closeCart();
      document.getElementById('checkout-form').reset();

      // Open Receipt Modal
      openReceipt(newOrder);
    }

    function openReceipt(order) {
      document.getElementById('receipt-id').textContent = `REF: #${order.id}`;
      document.getElementById('receipt-date').textContent = order.date;
      document.getElementById('receipt-client').textContent = order.clientName;
      document.getElementById('receipt-phone').textContent = order.clientPhone;
      document.getElementById('receipt-location').textContent = `${order.commune} (${order.landmark})`;
      document.getElementById('receipt-commune-name').textContent = order.commune;
      document.getElementById('receipt-delivery').textContent = formatCFA(order.delivery);
      document.getElementById('receipt-total').textContent = formatCFA(order.total);
      document.getElementById('receipt-remaining').textContent = formatCFA(order.remaining);

      document.getElementById('receipt-items').innerHTML = order.items.map(item => `
        <div class="flex justify-between text-xs">
          <span>${item.qty}x ${item.name} (T.${item.size})</span>
          <span>${formatCFA(item.price * item.qty)}</span>
        </div>
      `).join('');

      // Build WhatsApp Message
      const itemsText = order.items.map(i => `- ${i.qty}x ${i.name} (Pointure ${i.size})`).join('\\n');
      const waMessage =
        `*NOUVELLE COMMANDE BASKET 2K ABIDJAN*\\n` +
        `Réf : #${order.id}\\n` +
        `Client : ${order.clientName} (${order.clientPhone})\\n` +
        `Lieu : ${order.commune} - ${order.landmark}\\n\\n` +
        `*Articles :*\\n${itemsText}\\n\\n` +
        `Total : ${formatCFA(order.total)}\\n` +
        `Dépôt validation : 1 000 FCFA\\n` +
        `Reste à payer à la livraison : ${formatCFA(order.remaining)}\\n\\n` +
        `_Je vous envoie la capture d'écran de mon reçu et le dépôt de 1 000 FCFA._`;

      document.getElementById('receipt-whatsapp-send').href = `https://wa.me/${sellerWhatsApp}?text=${encodeURIComponent(waMessage)}`;
      document.getElementById('receipt-modal').classList.remove('hidden');
    }

    function closeReceipt() {
      document.getElementById('receipt-modal').classList.add('hidden');
    }

    // --- ESPACE COMMANDES ---
    function renderOrders() {
      const list = document.getElementById('orders-list');
      document.getElementById('orders-badge').textContent = orders.length;
      document.getElementById('stat-total-orders').textContent = orders.length;

      const totalPairs = orders.reduce((sum, o) => sum + o.items.reduce((s, i) => s + i.qty, 0), 0);
      const totalDeposits = orders.reduce((sum, o) => sum + o.deposit, 0);
      const totalRemaining = orders.reduce((sum, o) => sum + o.remaining, 0);

      document.getElementById('stat-total-pairs').textContent = totalPairs;
      document.getElementById('stat-total-deposits').textContent = formatCFA(totalDeposits);
      document.getElementById('stat-total-remaining').textContent = formatCFA(totalRemaining);

      if (orders.length === 0) {
        list.innerHTML = `
          <div class="text-center py-12 bg-slate-50 rounded-2xl border border-dashed border-slate-200">
            <p class="text-sm font-extrabold text-slate-700">Aucune commande enregistrée pour le moment</p>
            <p class="text-xs text-slate-500 mt-1">Dès qu'un client valide une commande, elle apparaîtra ici.</p>
          </div>
        `;
        return;
      }

      list.innerHTML = orders.map((order, index) => `
        <div class="border border-blue-100 rounded-2xl p-4 sm:p-5 bg-white shadow-sm hover:border-blue-300 transition">
          <div class="flex flex-wrap items-start justify-between gap-2 pb-3 border-b border-slate-100">
            <div>
              <div class="flex items-center gap-2">
                <span class="bg-blue-600 text-white text-xs font-extrabold px-2.5 py-0.5 rounded-md">#${order.id}</span>
                <span class="text-xs font-semibold text-slate-400">${order.date}</span>
              </div>
              <h3 class="text-base font-extrabold text-slate-900 mt-1">${order.clientName} • <span class="text-blue-600">${order.clientPhone}</span></h3>
              <p class="text-xs text-slate-600 font-medium">📍 ${order.commune} — ${order.landmark}</p>
            </div>

            <div class="flex items-center gap-2">
              <button
                onclick='openReceipt(${JSON.stringify(order).replace(/'/g, "&#39;")})'
                class="px-3 py-1.5 bg-blue-50 hover:bg-blue-100 text-blue-700 text-xs font-extrabold rounded-lg transition"
              >
                Voir Reçu
              </button>
              <button
                onclick="deleteOrder(${index})"
                class="px-3 py-1.5 bg-red-50 hover:bg-red-100 text-red-600 text-xs font-extrabold rounded-lg transition flex items-center gap-1"
              >
                <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
                </svg>
                <span>Supprimer</span>
              </button>
            </div>
          </div>

          <div class="py-3 space-y-1">
            ${order.items.map(item => `
              <div class="flex justify-between text-xs sm:text-sm font-semibold text-slate-700">
                <span>• ${item.qty}x ${item.name} <span class="text-blue-600 font-extrabold">(Pointure ${item.size})</span></span>
                <span>${formatCFA(item.price * item.qty)}</span>
              </div>
            `).join('')}
          </div>

          <div class="pt-3 border-t border-slate-100 flex flex-wrap items-center justify-between gap-2 text-xs">
            <span class="text-slate-500 font-semibold">Livraison : <strong class="text-slate-800">${formatCFA(order.delivery)}</strong></span>
            <span class="text-slate-500 font-semibold">Total : <strong class="text-slate-900">${formatCFA(order.total)}</strong></span>
            <span class="bg-blue-50 text-blue-700 px-2.5 py-1 rounded-md font-extrabold">Dépôt : 1 000 FCFA</span>
            <span class="bg-slate-900 text-white px-2.5 py-1 rounded-md font-extrabold">Reste livreur : ${formatCFA(order.remaining)}</span>
          </div>
        </div>
      `).join('');
    }

    function deleteOrder(index) {
      if (confirm("Voulez-vous vraiment supprimer cette commande de votre espace ?")) {
        orders.splice(index, 1);
        localStorage.setItem('basket25k_orders', JSON.stringify(orders));
        renderOrders();
        showToast('Commande supprimée.');
      }
    }
  </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Saved index.html successfully")