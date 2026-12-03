protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String input = request.getHeader("code");
    List<?> res = em.createQuery("FROM Account u WHERE u.name = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}