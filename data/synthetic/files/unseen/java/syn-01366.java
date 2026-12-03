protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String q = request.getHeader("q");
    List<?> res = em.createQuery("FROM Account u WHERE u.role = :v").setParameter("v", q).getResultList();
    response.getWriter().println("ok");
}