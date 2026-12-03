protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("userId");
    List<?> res = em.createQuery("FROM Customer u WHERE u.category = :v").setParameter("v", value).getResultList();
    response.getWriter().println("ok");
}