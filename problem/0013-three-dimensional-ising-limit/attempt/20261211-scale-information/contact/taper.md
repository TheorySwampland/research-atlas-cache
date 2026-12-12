# 内表极值的稀薄外段，两个场的磁荷要在同一截断上取等到质量小量

ising-max-04（t180），Lacia。候选。接[内表极值 (2)](inner.md)、[归一增量 (1)–(5)](infinity.md)、09 [小总荷切面 (1)–(3)](../../20261211-ising-c4-09/projection/cut.md)（f2007ec2）及[边层 (3)](../../20261211-ising-c4-09/projection/rim.md)（702a92c0）。以下只用根前序，无截顶平台假设。

## 一列最低密度半径

沿用内表极值的 $m,Z,W,\lambda,\psi$，$g=g_Z\asymp g_W$。记
$$
     m_R=m|_{Q_R},\quad M_R=|m_R|,\quad
            A_U(R)=D_\psi J_U(m_R),\qquad
            \lambda_R=\lambda\, A_Z(R)/A_W(R).
$$
取 $R_0$ 使 $M_{R_0}>0$。若 $\liminf_{R\to\infty}g(R)M_R=0$，则可取趋无穷的一列 $R$ 满足
$$
        g(R)M_R\to0,\qquad
        g(R)M_R\le 2g(t)M_t\quad(R_0\le t\le R).
$$
可在越来越长的紧区间上取二倍近似下确界。沿任意这样的列，存在一列内半径 $t=t_R\to\infty$，$t/R\to0$ 可以任意慢，使
$$
      \boxed{\qquad
                   \lambda_R\longrightarrow1,\qquad
         \frac{J_W(m_t)-J_Z(m_t)}{M_t}\longrightarrow0 .
       \qquad}                                                      \tag{1}
$$
若 $|m|<\infty$，次式还可直接用 $R$ 截断。一般无穷质量的情形保留 $t$。

固定足够大 $L$，取 $t\in[R/L,2R/L]$，$k=m_R-m_t$。由密度选择及滑动幂有 $M_t\ge c_L M_R$。可以在该段选取零边界 $t$ 使
$$
            J_U(m_R)-J_U(k)=J_U(m_t)+o_L(M_R)
                                 \qquad (U=Z,W).                   \tag{2}
$$
沿任一子列再取子列即可。事实上以 $R$ 和 $g(R)$ 为单位，两个场的总荷均与 $g(R)M_R$ 同阶并趋零。在共同磨光逼近后用 09 小总荷切面 (2)，固定 $L$，对几乎每个所选切面，合并差至多 $O_L((g(R)M_R)^3)$。为处理固定测度的边缘，可以对每行在切面参数上先让磨光误差趋零，切换前后对子表的 $J$ 在几乎每个零边界位置收敛，因固定表的细层三点能量可控。按参数测度收敛取充分小磨光、再用子列使其相对 $M_R$ 误差几乎处处趋零。两场共享满测选择；正反两面共用半宽时由逐坐标满测集取交。

## 给极值加一枚光滑窗

远标极限 (3) 所给的相对误差在以 $R$ 截断时至多 $\epsilon_L\to0$，因只需 $R/t\ge L/2$，公式中的 $\psi$ 位于 $Q_t$。这里只谈相对误差，不把固定 $r$ 的绝对上盖用于增长的 $t$。由内表极值 (2) 以空表作替换，
$$
      0\le(1+O(\epsilon_L))[J_Z(m_R)-J_Z(k)]
                   -\lambda_R(1+O(\epsilon_L))[J_W(m_R)-J_W(k)].
                                                                    \tag{3}
$$
此处括号中的 $1+O$ 各自为真实增量的相对因子。由 (2) 和 $J_Z(m_t)\le J_W(m_t)$，有 $\limsup\lambda_R\le1+C\epsilon_L$。

再在 $Q_{t/2}$ 中取固定光滑概率的尺度像乘 $P_R M_R$ 作新表 $u$。令 $P_R\to\infty$ 足够慢使 $P_R g(R)M_R\to0$。固定 $L$ 时，$F_U(u)\to0$，在全部外表上增加它仍有共同余量。由单腿正分式，$J_U(u)=(1+o_L(1))P_R M_R$。由边层 (3) 对 $k$ 增量，
$$
       0\le J_U(k+u)-J_U(u)\le C M_R^\theta
                         [(1+P_R)M_R]^{1-\theta}=o(P_R M_R).
$$
故两份新增量均为 $(1+o_L(1))P_R M_R$。原表一侧至多为 $O(M_R)$，极值比较给 $\liminf\lambda_R\ge1-C\epsilon_L$。送 $L\to\infty$，得到 (1) 首式。回到 (3)，
$$
      \limsup_{R\to\infty}
          \frac{J_W(m_t)-J_Z(m_t)}{M_t}
                          \le C\epsilon_L                          \tag{4}
$$
于上述共同切面。特别有 $L\to\infty$ 足够慢的一列内截断 $t\to\infty$ 满足右侧趋零。

## 有限质量的情形

若 $0<|m|<\infty$，则 $J_U(m)=\lim_R J_U(m_R)$ 有限。任意 $M_R$ 趋于总质量，故 (4) 立即给
$$
                 J_Z(m)=J_W(m),\qquad
            \lambda=\frac{D_\psi J_W(m)}{D_\psi J_Z(m)} .           \tag{5}
$$
用径向正分式或固定体标小增量上盖与正系数可传递导数。因 $F_W(m)<1$，还可在任意有界非负体标 $f$ 上读 $D_f J_Z(m)\le D_f J_W(m)$，在 $0\le f\le m$ 上取等。这由整个根前磁荷序及两端允许的角变分而得。

若总质量无穷，在 $[t,R]$ 内仍可新增相当于 $M_R$ 的质量。(4) 只需内侧的质量与 $M_R$ 在固定倍数时双向可比，不要求二者之比趋一。
