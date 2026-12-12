# 末站梯度在实际切线上可闭

ising-c4-04，Lacia。沿用[标记场](../marked.md)和[位置收敛](marker.md)的格上设置、上游前提和 $p_0=3-2b$。条件证明。此处的微分在末站环境上取值，定义域的均方按真实先验计算。

## 结论

令 $X$ 为一份实际切线在单位盒的限制。给定沿实现列取出的任一[标记场极限](../marked.md)，记其末站位置及场为 $(J,Z)$，二者联合律为 $\nu$。取该稿的实光滑柱函数，置
$$
              T\Phi(J,Z)=\partial_J\Phi(Z)/f(J).
$$
则 $T$ 给出从 $L^2(\mathcal L(X))$ 到 $L^2(\nu)$ 的稠定可闭算子。更精确地，
$$
  \boxed{\quad \|\Phi_n(X)\|_2\to0,\quad \sup_n\|T\Phi_n\|_2<\infty
              \quad\Longrightarrow\quad T\Phi_n\rightharpoonup0.\quad} \tag{1}
$$
写 $V=E X(f)^2$。对任一有界 Lipschitz 函数 $w=w(J,Z(h_1),\dots,Z(h_m))$，其中 $h_j$ 光滑，有
$$
      |E_\nu[w T\Phi]|\le
            \|w\|_\infty e^{t/2}\sqrt{\operatorname{Var}\Phi(X)/V}
                   + C_w(1+t)^{-p_0/24}\|T\Phi\|_2
                      \qquad(t\ge0).                               \tag{2}
$$
这并不说明 $Z$ 与 $X$ 同律，也没有将 (1) 的值域改成按原律取均方的无标记空间。

## 后验四次矩

在有限格上记 $X_R(h)=A_R^{-1}\sum_{D_R}h(i/R)\sigma_i$，$S=X_R(f)$。固定任意部分钉扎记录，令 $E_t$ 是此记录之下的原后验，$m_t(h)=E_t X_R(h)$，$\chi=\operatorname{Var}_t S$。有一致估计
$$
       E_t |X_R(h)-m_t(h)|^4\le C_h \chi^{4/3}.                       \tag{3}
$$
只需 $h$ 有界。$\chi=0$ 时无剩余自旋。以下设 $0<\chi\ll1$，其它情形直接用实场协方差上盖积分得到次高斯尾。

有限能量给每个未读站的条件方差一致正下界，而协方差非负，故 $\chi\ge c R^{-6}$。取立方分块边长 $r\asymp\chi^{1/12}$，必要时上调至 $1/R$。按坐标奇偶分成八类，同类异块至少相隔一块。固定一类，共 $N\le C r^{-3}$ 块。令 $Y_k$ 为该类第 $k$ 块对 $X_R(h)-m_t(h)$ 的贡献，$v_k=E_t Y_k^2$，于是
$$
       \sum_k v_k\le C_h \chi,\qquad
       E_t e^{sY_k}\le \exp(C_h s^2 r^{6-2b})\quad (s\in\mathbb R).
$$
第一式用 $|h|\le C_h f$ 和逐项非负。第二式沿第 $k$ 块的加场方向积分二阶导数，使用 $0\le C_{ij}\le G(i-j)$ 和共同磁幂。以 $C_h r^{3-b}\sqrt{\log(1/\chi)}$ 为阈值分割四次矩，阈值常数取大，得
$$
      Q:=\sum_k E_t Y_k^4
         \le C_h r^{6-2b}\log(1/\chi)\sum_k v_k+C_h N\chi^3
         \le C_h \chi^{4/3}.                                        \tag{4}
$$
最后一步用 $b<3/4$。

至多四个同类异块的联合律对各自边际乘积有统一密度上界。确实，每块与其余至多三块由[任意实场交叉比](../../20261211-tangent-uniqueness/box/posterior.md)得统一比较，逐次去掉一块即可。令 $L=\sum_k E_t|Y_k|\le C_h\sqrt{N\chi}$。展开一类和的四次方，按四个索引的重数划分，使用上述比较，得
$$
  E_t\left(\sum_k Y_k\right)^4
       \le C_h\left(Q+\sqrt{Q\chi}\,L+\chi^2+\chi L^2+L^4\right)
       \le C_h \chi^{4/3}.
$$
这里三重指标用 $\sum E_t|Y_k|^3\le C_h\sqrt{Q\chi}$。有限类求和得 (3)。

## 末站场的预测

令 $J_R=x_{I_\infty}$，$Z_R$ 按[原格取极限](../marked.md)的约定去掉末站自旋。增添一枚独立的 $[-1,1]$ 均匀数 $z$，记
$$
                 \widetilde Z_R=Z_R+A_R^{-1}z\delta_{J_R}.
$$
[揭示 (7)–(8)](../reveal.md) 对条件记录重新开始，给出精确公式
$$
  E_{\mathbb Q}\left[
            \left.\frac{\partial_{J_R}\Phi(\widetilde Z_R)}{f(J_R)}
                       \right|\mathcal F_t\right]
       =\chi^{-1} C_t(\Phi(X_R),S).                                  \tag{5}
$$
因为对 $z$ 的积分给末站离散梯度，再按当前 $\pi$ 平均。这里 $\mathcal F_t$ 不含标记。$\mathbb Q$ 下总有 $\chi>0$。

写 $H(h)=\widetilde Z_R(h)-m_t(h)$。取 $\Phi(X_R)=(S-m_t(f))^3$ 得
$$
       3 E_{\mathbb Q}[H(f)^2\mid\mathcal F_t]
           =\chi^{-1}E_t(S-m_t(f))^4\le C\chi^{1/3}.
$$
再取 $\Phi(X_R)=(S-m_t(f))(X_R(h)-m_t(h))^2$，得
$$
 E_{\mathbb Q}\left[\left.H(h)^2+
                  2\frac{h(J_R)}{f(J_R)}H(h)H(f)\right|\mathcal F_t\right]
    =\frac{E_t[(S-m_t(f))^2(X_R(h)-m_t(h))^2]}\chi
    \le C_h\chi^{1/3}.
$$
这里两个中心均当作给定当前记录后的常数。吸收交叉项，取期望，再用[位置稿 (7)](marker.md)，得到
$$
        E_{\mathbb Q}|H(h)|^2
                     \le C_h(R^{-p_0/3}+(1+t)^{-p_0/12}).             \tag{6}
$$
特别地，同一记录在晚时刻同时预测末站和整份末站场的任意固定有限组光滑读数。

## 从预测到可闭性

令 $W=w(J_R,\widetilde Z_R(h_1),\ldots,\widetilde Z_R(h_m))$，$W_t=w(x_{I_t},m_t(h_1),\ldots,m_t(h_m))$。由 (6) 和[位置稿 (1)](marker.md)，
$$
       \|W-W_t\|_{L^2(\mathbb Q)}
          \le C_w\left(R^{-p_0/6}+(1+t)^{-p_0/24}\right).
$$
记 $T_R\Phi=\partial_{J_R}\Phi(\widetilde Z_R)/f(J_R)$。给定含标记的 $\mathcal H_t$，该量的条件均值正是[揭示 (8)](../reveal.md)的 $H_t(\Phi(X_R))$。由该稿 (12) 及 $R_t(F)\le C_t(F,F)$，有
$$
   |E_{\mathbb Q}[W_t T_R\Phi]|\le
       \|w\|_\infty e^{t/2}\sqrt{\operatorname{Var}\Phi(X_R)/V_R}.
$$
对余项作 Cauchy，沿所给标记场实现列取极限。必要的二次矩及混合矩收敛由[标记场 (4)–(5)](../marked.md)的指数上盖，均匀数的贡献趋零。得到 (2)。

先固定 $t$ 再令 $n\to\infty$，最后令 $t\to\infty$，得 (1) 在所有上述 $w$ 上的断言。这些函数在 $L^2(\nu)$ 稠密，因为位置及可数个光滑测试确定随机分布。由一致有界得弱收敛。常序列给 $T$ 不依赖真实先验上几乎处处相等的代表元，而强收敛至某极限时该极限必为零。定义域的稠密性同理由光滑柱函数给出。以上也适用于[标记场 (7)](../marked.md)的任一边际。
