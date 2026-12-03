protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String input = request.getParameterValues("code")[0];
    List<?> res = em.createQuery("FROM Student u WHERE u.username = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}