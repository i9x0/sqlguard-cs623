protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("keyword")[0];
    List<?> res = em.createQuery("FROM Invoice u WHERE u.category = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}