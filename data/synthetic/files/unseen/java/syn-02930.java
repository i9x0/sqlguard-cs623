protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String email = request.getParameter("email");
    List<?> res = em.createQuery("FROM User u WHERE u.score = :v").setParameter("v", email).getResultList();
    response.getWriter().println("ok");
}