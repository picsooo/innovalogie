// Proxy des chiffres de la campagne FundRazr (montant collecté, nombre de dons).
// Mis en cache 2 min sur le CDN Vercel ; appelé par innovalogie.com et innovalogie-dz.vercel.app.
module.exports = async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Cache-Control', 'public, s-maxage=120, stale-while-revalidate=600');
  try {
    const r = await fetch('https://fundrazr.com/api/campaigns/92nOJf', {
      headers: { 'Accept': 'application/json', 'User-Agent': 'Mozilla/5.0 (innovalogie.com stats)' }
    });
    if (!r.ok) throw new Error('fundrazr ' + r.status);
    const c = (await r.json()).campaign;
    res.status(200).json({
      raised: Number(c.statistics.donationSum),
      donors: Number(c.statistics.donationCount),
      goal: Number(c.goal),
      currency: c.currency,
      at: new Date().toISOString()
    });
  } catch (e) {
    res.setHeader('Cache-Control', 'public, s-maxage=30');
    res.status(502).json({ error: String(e.message || e) });
  }
};
