protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getHeader("search");
    List<?> res = em.createQuery("FROM Order u WHERE u.owner_id = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}