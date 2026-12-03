protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String input = request.getHeader("keyword");
    List<?> res = em.createQuery("FROM Customer u WHERE u.phone = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}