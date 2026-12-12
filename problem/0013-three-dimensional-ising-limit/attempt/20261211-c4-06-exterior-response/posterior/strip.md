# 窄条极限中二次压力势消失，真面读数只留光锥频率

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 在一枚实际切线 $X$ 上，采用[二次压力势 (1)–(8)](potential.md)、[两磁窗入口 (1)–(2)](boundary.md)、[真面时间图 (1)–(2)](threshold.md)、05 [质量截断 (1)–(6)][cut]、t16w [窄条 (1)–(3)][strip]、[磁窗平方上盖][pair]及[线段密度 (1)][single]和各自候选前提。$\beta<3/4$ 为磁滑动上指数，$\sigma$ 固定在 $(\beta,3/4)$。配对按双线性延拓。

## 结论

沿水平第一轴取三个依次分离的小矩形 $I,U,J$。取 $a(y,z)$ 光滑紧支在 $I\times J$，$\chi$ 光滑紧支在 $U$，$b(s)$ 为一维光滑紧支窗。对 $R\ge2$ 写
$$
 \begin{aligned}
    f_R(x)&=\chi(x)e^{i R x_2},\\
    H_R(y,z)&=a(y,z)e^{-iR y_2}b\big(R(z_2-y_2)\big),\\
    P_R&=(\xi\otimes\xi)(H_R),\qquad
          C_b(w)=\int b(s)e^{iws}\,ds .
 \end{aligned}
$$
对任意充分小的 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
     |\mathcal J(f_R;P_R)|
                  &\le C_\epsilon R^{\beta-1+\epsilon},\\
    \left|\left\langle (A-R)N_X(f_R),P_R\right\rangle\right|
                  &\le C_\epsilon R^{\beta-1+\epsilon}.
 \end{aligned}}                                                      \tag{1}
$$
第一行就是整个二次权环带和的外导数除以负四。第二行中 $A$ 按两个时间幂分给两槽，$A-R$ 本身没有在整面算子范数中估计。特别有
$$
 \boxed{\begin{split}
   \lim_{R\to\infty}\langle A N_X(f_R),P_R\rangle
     &=-\int dr\,d\ell\ \Lambda_{X,c}(r,\ell) C_b(\ell/r)\\
     &\qquad\qquad\cdot\int_{\mathbb R^2}
             a(y,y+r e_1)\chi(y+\ell e_1)\,d^2y .
 \end{split}}                                                        \tag{2}
$$
内段 $r\Lambda_{X,c}(r,rw)=-\partial_w^2 P_X(r,w)$，与接触参数 $c$ 无关。若 $P_X$ 非零，则可取一组固定窗使 (2) 严格非零。此时普通磁配对为 $R^{-1}$ 量级，时间导数配对却为常数量级，二次压力势项为严格负幂。

## 保留一腿的磁单位

按[两磁窗入口 (2)](boundary.md)，
$$
          B(H_R)\le C R^{\beta-3/2},\qquad
          \|Z(f_R;P_R)\|_2\le C R^{\beta-1}.                        \tag{3}
$$
确实固定 $y$ 后，$H_R(y,\cdot)$ 的 Fourier 变换由任意固定 $n$ 的
$$
             C_n R^{-1}(1+|p_1|+|p_2|/R)^{-n}
$$
控制。固定 $z$ 时的另一窗同样成立，因为固定 $z$ 后 $y_2$ 的频率只移一倍 $R$。按[磁窗平方上盖][pair]取权 $(1+|p|)^{2\beta-2}$ 后积分，得到二次范数平方 $O(R^{2\beta-3})$，使用 $2\beta>1$。在入口 (2) 取 $l=R^{-1}$。按该稿 (1)，有固定 $s_0>0$ 使 $\|Z(f_R;P_R)\|_{\mathcal H^{s_0}}\le C R^m$，某个有限 $m$，因全部固定有限阶光滑半范数只有多项式增长。故取 $s>0$ 充分小，插值得
$$
                     \|Z(f_R;P_R)\|_{\mathcal H^s}
                                      \le C_\epsilon R^{\beta-1+\epsilon}.
$$
[二次压力势 (3)](potential.md)对任意固定大截断立即给 (1) 首行相应的部分。

对该截断的外尾，在[二次压力势 (8)](potential.md)可将截断半径固定为某一充分大的常数。所需的是
$$
           \limsup_{t\downarrow0}
             t^{-1}\|\mathbf1_U D e^{-tA}P_R\|_{L^2(\pi M)}
                                       \le C_\epsilon R^{\beta-1+\epsilon}.
                                                                    \tag{4}
$$
先将 $a(y,z)$ 在略大的分离矩形中作带光滑截断的 Fourier 级数展开，再对 $b$ 作 Fourier 反演。除去固定频率移位，每一份是
$$
        \phi_v(y)=a_1(y)e^{-iR(1+v)y_2},\qquad
        \psi_v(z)=a_2(z)e^{iR v z_2},
$$
以 $\widehat b(v)\,dv/(2\pi)$ 积分。傅里叶级数引起的固定频率移位可在常数中付固定多项式。由[二次压力势 (6)](potential.md)，取 $t\downarrow0$ 后两项分别包含一份真实面磁窗和一份 $r_{\phi_v}$ 或 $r_{\psi_v}$。后者在 $U$ 上的上确界有所有高矩的统一上盖，因为分离的 $k(y,z)$ 有确定上盖且只需各窗的模。$M(U)$ 同样有所有高矩。前者的二次范数至多 $C(1+R|1+v|)^{\beta-1}$ 或 $C(1+R|v|)^{\beta-1}$，由[磁窗平方上盖][pair]。以固定高矩插值至略大于二的阶数，幂可改为 $\beta-1+\epsilon$。由 Hölder 和 $|v|^{\beta-1+\epsilon},|1+v|^{\beta-1+\epsilon}$ 在对应奇点可积，按 $v$ 积分得到 (4)。固定 $R$ 先取极限的换序由[二次压力势 (7)](potential.md)给出的上确界控制。代回 (8) 即得 (1) 首行。

## 质量固定截断后的色散

$D=I\cup J$，取[质量截断 (3)][cut]的实偶乘子 $\chi_0(m)$，$\chi_0(0)=1$，其余弦原像光滑紧支在充分小的时间区间。用 $\ell_0$ 表迹的逆质量平方真空波，以免与 (2) 的长度变量混淆。写 $W=\chi_0(M_{\rm phys})\ell_0$，$M_{\rm phys}^2=A^2-|\mathbf P|^2$。按[真面能量域 (8)](domain.md)和该质量截断公式，
$$
      (N_X(f_R),P_R)=2(A W(f_R),P_R).
$$
此外[二次压力势 (2)](potential.md)次行给出
$$
 \langle A N_X(f_R),P_R\rangle
       =4\mathcal J(f_R;P_R)+2(A^2 W(f_R),P_R)
                                      +O_n(R^{-n}\|P_R\|_2)          \tag{5}
$$
对任意 $n$。确实 $q_D(f_R)-P_D W(f_R)$ 是 $D$ 上测试的解析核作用在 $f_R$ 上。可对 $-\Delta f_R$ 作同样处理。分离的 $\Theta(f_R,0)$ 测试也有同一界。且 $A^2 W-|\mathbf P|^2 W=\chi_0(M_{\rm phys})\Theta$，它仍对分离资料给出解析核。后一点可直接在[质量截断 (6)][cut]的两边作用 $-\partial_s^2+\Delta$，取实时间 $s=0$。其余弦截断可事先按固定分离余量选得充分小。

有
$$
                     \|A(A-R) W(f_R)\|_2\le C\sqrt R.
                                                                    \tag{6}
$$
在质量谱与动量 $(m,k)$ 上，左边平方为
$$
           \int |\widehat f_R(k)|^2
              \int E(E-R)^2|\chi_0(m)|^2\,\frac{d\rho_0(m)}2
                                             \frac{d^2 k}{(2\pi)^2},
          \qquad E=\sqrt{m^2+|k|^2}.
$$
因为 $|E-R|\le m+|k-Re_2|$，$\chi_0$ 与 $\widehat\chi$ 迅降，质量测度有线性上盖，得 (6)。另一方面[窄条 (3)][strip]有 $\|P_R\|_2\le C R^{2\beta-5/2}$。于是 (6) 在 (5) 中多付的量至多 $C R^{2\beta-2}$，与 (1) 首行合并给次行。

最后 $R(N_X(f_R),P_R)=-2R(w_D(f_R),P_R)$，由[窄条 (2)][strip]给 (2)。只需取 $b$ 为该稿的非负小支撑偶窗，便可令 $C_b>0$ 在 $[0,1]$ 上。若 $\Lambda_{X,c}$ 在某一点非零，可按[单切线 (1)][single]的内段连续性取同号小开片及相应三窗使 (2) 右边非零。若所有内段均为零，由 $P_X$ 两端取零即可知 $P_X=0$。

**范围与版本**　(1) 把这组真实面测量中 $A-R$ 的贡献和二次压力势都压到零，未控制 $R(N_X(f_R),P_R)$ 本身。因此仍未得到能接到[整场选择][selection]的零值。采用二次压力势 835ce6eb1587、两磁窗入口 a69c6f496324、真面时间图 6c490a234cfe、05 质量截断 539992d3a722、t16w 窄条 e2a57a27e2b5。

[cut]: ../../20261211-ising-c4-05/globe/frequency.md
[strip]: ../../20261211-conformal-locality/shellflux/strip.md
[pair]: ../../20261211-conformal-locality/shellflux/segment.md
[single]: ../../20261211-conformal-locality/light/single.md
[selection]: ../../20261211-conformal-locality/light/selection.md
