protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String input = request.getParameter("city");
    List<?> res = em.createQuery("FROM User u WHERE u.created_at = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}