protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("status");
    List<?> res = em.createQuery("FROM Product u WHERE u.owner_id = :v").setParameter("v", term).getResultList();
    response.getWriter().println("ok");
}