protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("q");
    List<?> res = em.createQuery("FROM Customer u WHERE u.email = :v").setParameter("v", term).getResultList();
    response.getWriter().println("ok");
}