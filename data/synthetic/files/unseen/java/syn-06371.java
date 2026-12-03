protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String username = request.getParameter("username");
    List<?> res = em.createQuery("FROM Account u WHERE u.price = :v").setParameter("v", username).getResultList();
    response.getWriter().println("ok");
}