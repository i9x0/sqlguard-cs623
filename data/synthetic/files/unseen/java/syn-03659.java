protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String value = request.getHeader("term");
    List<?> res = em.createQuery("FROM Account u WHERE u.email = :v").setParameter("v", value).getResultList();
    response.getWriter().println("ok");
}