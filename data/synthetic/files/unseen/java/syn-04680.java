protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("pid");
    List<?> res = em.createQuery("FROM Employee u WHERE u.id = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}