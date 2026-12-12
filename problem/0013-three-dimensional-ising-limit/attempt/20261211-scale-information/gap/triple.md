# 三标累积量对外壁翻号的响应

ising-04，Lacia。用[换壳稿 (1)–(6)](parity.md)的记号和候选输入。$|u|\le h$，$h$ 非负有限支撑，$H=\sup_i V_i\le1$。$V$、$w$ 和 $a$ 均用 $h$ 计算。$h$ 支在 $B_r(o)$，$r\ge1$，读外壳 $P=\partial B_{Mr}(o)$，$M$ 充分大固定。$\kappa^\eta$ 表施加实场 $u$ 后给定 $P$ 上图样 $\eta$ 的累积量。容许重合标记。

## 结论

置 $\mathcal T(h)=\sum_i h_i V_i$。对任意 $\eta$ 有
$$
 \boxed{\quad
 \sum_{i,j,k}h_i h_j h_k
      |\kappa^\eta_3(i,j,k)-\kappa^{-\eta}_3(i,j,k)|
                   \le C g_r\,\mathcal T(h).
 \quad}                                                              \tag{1}
$$
更精确地，以 $i,j$ 为最近一对，$\ell$ 为其间距，$d$ 为三标直径，均至少取一，并向上取二幂。写 $w_{ij}(\ell)=w_i(\ell)+w_j(\ell)$。当 $d$ 至少是 $\ell$ 的充分大固定倍时有
$$
 \begin{split}
  |\kappa^\eta_3(i,j,k)-\kappa^{-\eta}_3(i,j,k)|
   \le Cg_r\{q_d+g_\ell g_d w_{ij}(\ell)
                   [w_i(d)+w_k(d)+g_r/g_d]\}.
 \end{split}                                                        \tag{2}
$$
其余情形单用 $C g_r q_d$ 即够。这里不把 $g_\ell g_d$ 单独当作可和上盖。

## 两标先汇合

全格实场 $u$ 的均值记 $m_i$，令 $Y_i=\sigma_i-m_i$。定义
$$
          F=Y_i Y_j-E_u(Y_iY_j).
$$
在 $i,j$ 各取半径约 $\ell/32$ 的互不相交小壳，再以 $i$ 为心取半径约 $4\ell$ 的合并壳。所有自由选择的壳遵守[换壳 (1)](parity.md#选壳)，各倍率可在固定小段内调整。记 $F_s$ 为 $F$ 在以 $i$ 为心标度 $s$ 壳上的条件均值，先以 $s=\ell$ 记合并壳。由 Markov 性，可先把 $Y_i,Y_j$ 分别换成小壳预测。两者上确界均至多 $C g_\ell$，偶部上盖分别多 $w_i(\ell),w_j(\ell)$，由[换壳 (6)](parity.md#单站与居中)。故
$$
       \|F_\ell\|_\infty\le C q_\ell,\qquad
       \|O F_\ell\|_\infty\le C q_\ell w_{ij}(\ell).                  \tag{3}
$$
第二式还用到小壳联合表给定合并壳后的第二种比较。以零场条件核作用到两个预测量的乘积，奇部只来自一个预测的偶部，换回实际核代价至多 $C q_\ell a_i(A\ell)$，已计入 (3)。$\ell$ 有固定上盖时可直接保留各站。若 $i=j$，用 $F=-2m_iY_i$ 和 $|m_i|\le Cw_i(1)$ 即可。

设 $d\gg\ell$。再取标度 $d$ 的两枚壳，一枚以 $i$ 为心包含 $i,j$，另一枚以 $k$ 为心，两者半径均约 $d/32$。仍记前者的预测为 $F_d$。由[换壳 (2)、(4)、(5)](parity.md#穿过多层) 与 (3)，置 $A=g_\ell g_d w_{ij}(\ell)$，有
$$
       \|F_d\|_\infty\le C(q_d+A),\qquad
       \|E F_d\|_\infty\le C(q_d+A w_i(d)).                          \tag{4}
$$
确实偶输入全程用零场给 $C q_d$。偶输入的差先付 $w_i(\ell)$，若输出还取偶部，双差再付 $w_i(d)$，单差由换壳稿的额外小幂求和。奇输入自带 $w_{ij}(\ell)$，回到偶部要再付 $w_i(d)$。居中用 $E_u F_d=0$，把模常数上盖还原时多出 $w_i(d)$ 乘首个上盖。

## 第三标与外壁

$Y_k$ 在自己的 $d$ 壳上的条件均值记为 $D_k$，有 $\|D_k\|_\infty\le C g_d,\ \|E D_k\|_\infty\le C g_d w_k(d)$。再把 $F_d D_k$ 一起投到以 $i$ 为心、半径约 $4d$ 的壳，记作 $U$。同 (3) 使用第二种比较，得到
$$
    \|U\|_\infty\le Cg_d(q_d+A),\qquad
    \|O U\|_\infty\le Cg_d\{q_d+A[w_i(d)+w_k(d)]\}.
$$
以[换壳 (2)、(4)](parity.md#穿过多层) 传至 $P$ 后只读奇部，偶输入可减去零场全段。得到
$$
     |E^\eta[F Y_k]-E^{-\eta}[F Y_k]|
           \le Cg_r\{q_d+A[w_i(d)+w_k(d)]\}.                        \tag{5}
$$
还需处理条件中心化。记 $b_i=E^\eta Y_i$，有 $|b_i|,|b_j|,|b_k|\le Cg_r$，用全格实场是外壁条件的混合。于是
$$
 \kappa^\eta_3=E^\eta[FY_k]-b_k E^\eta F
             -b_i E^\eta[Y_jY_k]-b_j E^\eta[Y_iY_k]+2b_i b_j b_k.
$$
其中 $|E^\eta F|\le C(g_r/g_d)(q_d+A)$，由全格中心化和 (4)。两个远对各在分离的小壳上先投影，得 $|E^\eta[Y_jY_k]|+|E^\eta[Y_iY_k]|\le Cq_d$。对 $-\eta$ 同样。这证明 (2)。

若三标互距可比，直接在三个分离小壳上先投影，乘积上盖为 $C g_d^3$，再用全段实场上盖 $C g_r/g_d$ 求两外壁的差。条件均值乘两标项仍至多 $C g_r q_d$。当 $d$ 有固定上盖时，含重合站也直接对局部乘积求外壁差。

## 同窗求和

$q_d$ 项用
$$
                 \sum_{i,j,k} h_i h_j h_k q_d\le C\mathcal T(h).
$$
固定 $i$ 后，对每个 $d$ 把其余两站都放入 $B_d(i)$ 即可。其余项定义
$$
    B_i=\sum_{s\ge1}g_s\sum_{j\in B_s(i)}h_j [w_i(s)+w_j(s)] .
$$
则
$$
                   \sum_i h_i B_i^2\le C H\,\mathcal T(h).          \tag{6}
$$
第一部分由 $\sum_s a_i(s) w_i(s)\le C V_i$，用几何卷积的二次上盖。第二部分将 $B_i$ 与非负 $f_i$ 按 $h_i$ 配对，交换 $i,j$。以
$$
    \mathcal M_h f(j)=
          \sup_{s\ge1}\frac{\sum_{i\in B_s(j)}h_i f_i}{h(B_{4s}(j))}
$$
控制内和，空分母置零。此极大函数在 $L^2(h)$ 一致有界。确实对超水平集按半径递减挑不交的见证球，其三倍球覆盖该集，故有弱一型。半径可先截断。从弱一型对 $f\mathbf1_{\{f>\lambda/2\}}$ 积分得二型。于是配对至多
$$
 C\sum_j h_j\mathcal M_h f(j)\sum_s a_j(4s) w_j(s)
     \le C\|f\|_{L^2(h)}(H\mathcal T(h))^{1/2}.
$$
这给出 (6)，不需 $h$ 倍增。

最后，对 (2) 中 $A$ 的部分，固定 $i$，去掉 $\ell\le d$ 及最近对条件，先分别求 $j,k$。两份 $w$ 的乘积至多贡献 $\sum_i h_i B_i^2$。$g_r/g_d$ 的部分至多贡献
$$
   \sum_i h_i B_i\sum_{d\le4r} a_i(d)g_r/g_d
              \le C\sum_i h_i B_i\sqrt{V_i}
              \le C\sqrt H\,\mathcal T(h).
$$
用滑动幂和 (6)。最后取有限种标号置换即为 (1)。实场可逐站变号，代价仍按同一份 $h$。
