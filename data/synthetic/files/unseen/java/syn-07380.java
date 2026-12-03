protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String term = request.getHeader("q");
    List<?> res = em.createQuery("FROM Student u WHERE u.created_at = :v").setParameter("v", term).getResultList();
    response.getWriter().println("ok");
}