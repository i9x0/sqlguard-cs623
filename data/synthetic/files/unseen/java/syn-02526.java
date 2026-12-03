protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("username");
    List<?> res = em.createQuery("FROM Order u WHERE u.score = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}