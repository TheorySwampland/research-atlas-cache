# 原格的空间变速热浴收敛到同一局部法向型

采用[格点质量 (1)–(5)](mass.md)、[逐记录稠密性 (1)](fiber.md)、[同速热浴 (1)–(6)](../shell/ordinary.md)和 t15j [链式法则 (1)–(2)](../../20261211-ising-c4-05/energy/chain.md)。本页不要求任一切线有伸缩律。$D_i$ 为原格半差，$D$ 为真面闭梯度，$A=D^*D$，$\mu(d\xi,dy)=\pi_X(d\xi)M_\xi(dy)$。两个空间间的强弱收敛采用[热浴稿 (4)–(5)](../shell/heat.md)的含义。

## 结论

固定任一连续面速率 $c:P\to[\delta,\delta^{-1}]$，$0<\delta<1$。原格与真面分别取型

$$
 \begin{aligned}
   \mathfrak a_R^c(v)&=\frac{\gamma_*R}{2}
                 \sum_i c(i/R) E_\pi[a_i(D_i v)^2],\\
   \mathfrak a^c(v)&=\int c(y)|D v(\xi,y)|^2\,d\mu .
 \end{aligned}
$$

$a_i=1-m_i^2$ 为原格条件方差。按各自无权型域取闭型，非负自伴算子记作 $C_R^c,A^c$。则沿当前任一实际切线，

$$
       \boxed{\quad \mathfrak a_R^c\longrightarrow\mathfrak a^c
           \text{ 按 Mosco 收敛},\qquad
              e^{-s C_R^c}\longrightarrow e^{-s A^c}
             \text{ 强收敛 }(s>0).\quad}                           \tag{1}
$$

$c=c_0+\varphi$、$\varphi$ 光滑紧支时，$A^c$ 在正高度预测上恰为 $c_0 A+L_\varphi$。这是因为对另一预测配对，右边正是[平方通量 (2)](../../20261211-ising-c4-05/energy/square.md)；另一预测的集合为型核，原有的 $L_\varphi$ 值为二次可积。有限次不同速率、不同正时长的乘积也逐次强收敛。$\gamma_*$ 不按速率或切线重选。

## 充分多的测试

令 $g=P_t F$，$t>0$，$F$ 为有界连续紧支面柱。取 $g_R=e^{-t C_R^1} F_R$。由同速定理和有界连续谱函数演算，

$$
    g_R\to g,\qquad C_R^1 g_R\to A g\qquad\text{强收敛} .
$$

后一式用 $x e^{-t x}$ 在 $[0,\infty]$ 上被热函数多项式一致逼近。$g_R$ 一致有界。$b=P_s G$ 及 $b_R$ 同样取。对格面函数 $v$ 定义 $\bar v_i=(v(\eta^{i,+})+v(\eta^{i,-}))/2$。置 $\ell_R=\gamma_*R/2$。记

$$
       \Gamma_R(b_R,g_R)=\ell_R\sum_i a_i D_i b_R D_i g_R .
$$

由格点质量 (5)，$\Gamma_R(b_R,g_R)\to\Gamma(b,g)=\int D b\,D g\,dM$ 于 $L^1$。后者属 $L^2$，见链式法则稿末节。还有

$$
               \ell_R E_\pi\sum_i a_i(D_i g_R)^4\to0 .            \tag{2}
$$

确实格上半差有一致上界。按同速稿 (6)，用固定连续有界乘子乘同一高度真实预测梯度作逼近，后者每分量上确界为 $O(R^{-p})$，$p>1$。在固定乘子下，逼近向量的缩放二次范数一致有界。用 $|u|^4\le 2|u|^2(|u-v|^2+|v|^2)$，先送 $R$ 后改善逼近，得 (2)。

设 $v_R$ 一致有界，弱收敛到 $v$，且 $\sup_R\mathfrak a_R^1(v_R)<\infty$。则 $v\in\operatorname{Dom} A^{1/2}$，由原有无权 Mosco 下界。并且

$$
 \boxed{\quad
   \ell_R E_\pi\sum_i a_i D_i v_R\,\bar b_{R,i}\,D_i g_R
                   \longrightarrow \int b\, Dv\, Dg\,d\mu .\quad} \tag{3}
$$

这里 $\bar b_{R,i}$ 是 $b_R$ 的站均值。用半差乘积公式，左边精确为

$$
      \langle v_R b_R,C_R^1 g_R\rangle
         -\ell_R E_\pi\sum_i a_i\bar v_{R,i}D_i b_R D_i g_R .
$$

第一项由强弱收敛趋于 $E[v b A g]$。第二项将 $\bar v_{R,i}$ 换为 $v_R$ 时，误差由 Cauchy 至多为

$$
  \mathfrak a_R^1(v_R)^{1/2}
   \left(\ell_R E_\pi\sum_i a_i(D_i b_R)^2(D_i g_R)^2\right)^{1/2}
                                 =o(1)
$$

由 (2) 两次应用。现在用 $\Gamma_R$ 的一次收敛及 $v_R$ 一致有界，得极限 $E[v\Gamma(b,g)]$。严谨地先用有界连续面柱 $J$ 在二次中逼近 $\Gamma(b,g)$，以 $J_R$ 测试弱收敛，再用一次误差。最后

$$
        E[v b A g]- E[v\Gamma(b,g)]=\int b\, Dv\,Dg\,d\mu .
$$

对 $v$ 也是正时间预测时这是链式法则。一般 $v$ 按型核逼近即可，因为 $b A g,\Gamma(b,g)$ 都在二次空间。

## 型下界

取 $Z=\sum_j b_j D g_j$，对应 $Z_{R,i}=\sum_j \bar b_{j,R,i}D_i g_{j,R}$，有限求和。则

$$
         \ell_R E_\pi\sum_i a_i c(i/R)^{-1} Z_{R,i}^2
                        \longrightarrow \int c^{-1} Z^2\,d\mu .
$$

用 (2) 和有界性先去掉所有站均值，再用格点质量 (5) 的有权一次收敛和有界乘子按概率收敛。现在由配方及 (3) 得

$$
       \liminf_R\mathfrak a_R^c(v_R)
            \ge 2\int Dv Z\,d\mu-\int c^{-1} Z^2\,d\mu .
$$

这些 $Z$ 由逐记录稠密性在 $L^2(\mu)$ 中稠密。取上确界即证一致有界 $v_R$ 的下界。

一般弱收敛列取达到下极限的子列，假定下极限有限。每个 $k\ge1$ 作 $[-k,k]$ 截断，沿共同子列抽得各截断弱极限 $v^{(k)}$。弱子列紧性可在共同耦合的二次空间使用，极限取关于 $\xi$ 的投影，或只在可数稠密测试上对角取极限。截断不增能量，故 $\mathfrak a^c(v^{(k)})$ 都不超过原下极限。又 $\sup_R E[|v_R|\mathbf1_{|v_R|>k}]\le C/k$，在有界柱测试上即有 $v^{(k)}\rightharpoonup v$，二次一致有界使之推广到全空间。闭型的弱下半连续性给一般下界。

## 恢复和半群

对 $g=P_t F$ 取前述 $g_R$，格点质量 (5) 即给 $\mathfrak a_R^c(g_R)\to\mathfrak a^c(g)$，有限和由极化也成立。由于 $c$ 有固定正上下界，该集合的线性张成仍是型核。按型范数近似后作对角选择即得所有恢复列。

预解式的二次泛函用下界、恢复列及极小点唯一性给弱收敛，再用极小值收敛和能量下界得范数收敛。强收敛随之成立，可将范数平方差对目标的强逼近展开。取预解式多项式一致逼近 $e^{-s x}$ 得 (1)。有限次复合用二次压缩。即使每一步选用另一正连续速率，这里也只对一条实际切线的相应半群作了识别。
