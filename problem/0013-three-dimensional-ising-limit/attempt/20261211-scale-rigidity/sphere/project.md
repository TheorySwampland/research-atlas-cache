# 只用长度投影误差控制单磁压力

采用[严格代价 (1)](detect.md)的 $J,w,H,A_d,W_d,F_S,I,P_T$ 和 $V_X(d)$。这里 $J$ 表参数紧段，单磁等距嵌入写 $I$。只用 t16w [磁谱与长度支撑 (1)–(2)][scalar]和[取等选择][select]，最后一节另用 02 [预解范数 (1)–(3)][variance]。均保留其候选前提。本稿在任意一枚实际切线内运算，**不需**先取带边弱极限或假设 $b\ne0$。

记 $\delta=(d-1)/2>0$，$\mathcal L_d=-\partial_m^2-(d-2)m^{-1}\partial_m$，$m$ 为质量参数。$V=V_X(d)$ 是 $P_T IF_S-IF_T$ 在 $T<S$ 上的加权平方。得到
$$
 \boxed{\begin{gathered}
   V_X(d)=0\ \Longrightarrow\
          K_X(R)=R^{-d}\text{ 且 }X\text{ 整场尺度固定},\\
   |\delta_X(1)-\delta|+|e_X(1)|+E_X(1)
                       \le C_J\sqrt{V_X(d)} .
 \end{gathered}}                                                    \tag{1}
$$
$\delta_X,e_X,E_X$ 全按 02 的单位，特别 $E_X$ 已是向量范数**平方**。第一行不需要第二行的真空与应力输入。

## 积掉长度投影

对偶 Schwartz 长度窗 $f$，置 $\Phi_f(m)=-\int_0^\infty f'(S)F_S(m)\,dS$。有
$$
 \begin{aligned}
   \Lambda^2 I\Phi_f-I\mathcal L_d\Phi_f
        &=\int_0^\infty f'(S)\int_0^S
                          2T(P_T IF_S-IF_T)\,dT\,dS,\\
   \|\Lambda^2 I\Phi_f-I\mathcal L_d\Phi_f\|^2
        &\le 4 W_d A_d H\, V
              \int_0^\infty \frac{|f'(S)|^2}{w(S)}
                                     \int_0^S\frac{4T^2}{w(T)}dT\,dS .
 \end{aligned}                                                      \tag{2}
$$
确实，由长度支撑，
$\Lambda^2 IF_S=S^2 IF_S-\int_0^S 2T P_T IF_S\,dT$。
再用[长度微分公式](stability.md#带长度权的向量误差) $\mathcal L_d\Phi_f=\Phi_{S^2 f}$，分部后正好得到第一行，第二行是 Cauchy。绝对可积可分别按[角平均 (4)](average.md)及窗在零端的偶性检查。注意内层积分在 $S\le1$ 时为 $O(S^2)$，大端至多多项式。

## 高斯磁波给出候选指数

在 (2) 取 $f_t(S)=(2t)^{-\delta}e^{-S^2/(4t)}$，则 $\Phi_{f_t}=e^{-t m^2}$。右端去掉 $V$ 后在 $t$ 的每一正紧段上一致有界。对参数 $s,t$ 不同的两枚高斯，用 $\Lambda^2$ 对称及
$$
            \mathcal L_d e^{-t m^2}
                     =(4t\delta-4t^2m^2)e^{-t m^2}
$$
即得，写 $B(u)=\int e^{-u m^2}d\rho_X(m)$，
$$
       |\delta B(u)+u B'(u)|\le C_{J,L}\sqrt V,
               \qquad L^{-1}\le u\le L .                         \tag{3}
$$
取 $s=u/3,t=2u/3$ 即可。若 $V=0$，得 $B(u)=B(1)u^{-\delta}$，由 Laplace 唯一性及 $K_X(1)=1$ 得 $\rho_X=\rho_d$。再用 $P_T IF_S=IF_T$ 和[严格代价稿 (2)](detect.md)的交织论证，得 (1) 第一行。

并且只要 $d\ge2$，就有 $V\ge c_J>0$。确实，$B(1)\ge c$，因 $\int e^{-m}d\rho_X=1/(2\pi)$，共同磁谱上盖允许先截到大固定质量。又 $B(u)\le C u^{-(\beta-1/2)}$ 于 $0<u\le1$。选取固定充分小的 $u_0$，使 $u_0^\delta B(u_0)<c/2$ 对 $\delta\ge1/2$ 成立，按 (3) 积分 $u^\delta B(u)$ 即得结论。因此证明其余估计只须处理 $1<d<2$。参数总限制于 $J$。

## 两个不同的预解幂次

记 $R=(1+m^2)^{-1}$，$F_j=\int R^j d\rho_X$。对 $a=3/4,1,5/4,2$ 有
$$
      \|\Lambda^2 I R^a-I[4a\delta R^{a+1}
                     -4a(a+1)m^2 R^{a+2}]\|\le C_J\sqrt V .         \tag{4}
$$
用 $t^{a-1}e^{-t}/\Gamma(a)$ 积分高斯窗。为证在 (2) 中一致有界，可先截到 $\epsilon\le t\le1/\epsilon$。在 $S\le1$ 的导数上盖为
$$
   C S\int_0^\infty t^{a-\delta-2} e^{-t-S^2/(4t)}\,dt
                            \le C S^{-1/2}.
$$
这是 $a-\delta\ge1/4$ 和小 $t$ 时以 $S^2/t$ 换元的结果。大 $S$ 指数下降。故 (2) 最后一重积分在零端至多付 $C\int_0^1 dS$。去截断时加权导数以支配收敛趋近，磁波及其 $\mathcal L_d$ 像在实际二次空间收敛，由闭性即得 (4)。这里无须把预解窗本身当作 Schwartz 窗。

对 $a\ne b$ 以 (4) 互测，两次主项相减给
$$
     \left|4(a-b)
       \left[\delta F_{a+b+1}
          -(a+b+1)\int m^2 R^{a+b+2}d\rho_X\right]\right|
                        \le C_J\sqrt V .                           \tag{5}
$$
取 $(3/4,5/4)$ 和 $(1,2)$。因 $F_3,F_4$ 一致离零，得
$$
 \left|\delta-3(1-F_4/F_3)\right|
 +\left|\delta-4(1-F_5/F_4)\right|\le C_J\sqrt V .
$$
选两个不同幂次并令它们和为二，是为了直接读到 02 的 $\delta_X(1)$。若两槽同为一次，交叉差恒零。

## 02 的压力与全重数范数

记 $N=F_3$，$\delta_X=3(1-F_4/F_3)$，$k=\|\Lambda I R\|^2$，$e_X=\delta_X/3-k/(4N)$。由 (4) 一次项
$$
       \frac{k}{4N}=\delta-\frac23\delta_X+O_J(\sqrt V),
                  \qquad e_X=\delta_X-\delta+O_J(\sqrt V).
$$
再令 $K_{12}=\Re\langle\Lambda I R,\Lambda I R^2\rangle$，同式给
$$
        K_{12}=4\delta F_4-8(F_4-F_5)+O_J(\sqrt V).
$$
用 05 [两枚真面读数 (4)][allow]或 02 [预解范数 (1)][variance]，有
$$
 N(e_X-E_X)= K_{12}-\frac{3F_4}{2F_3}k
                       -4F_5+F_4+\frac{3F_4^2}{F_3}.
$$
代入 $F_4/F_3=1-\delta/3+O_J(\sqrt V)$ 及 $F_5/F_4=1-\delta/4+O_J(\sqrt V)$，主项抵消，得 (1) 第二行。$d\ge2$ 时只用上节的正下盖及 02 范数稿中 $0\le k/(4N)\le1$ 和 $E_X$ 一致有界。并未把 (4) 无质量权的二次界直接乘上无界质量算子。

故[严格代价](detect.md)至少为 $c_J(|e_X(1)|^2+E_X(1)^2)$。按 02 [原格回归 (1)][balance]，若 C 失败，其非固定回归测度下 $e_X(1)$ 的积分严格正，于是长度投影误差本身在正测度集上必须可检出。反向上盖仍缺。

[scalar]: ../../20261211-conformal-locality/light/scalar.md
[select]: ../../20261211-conformal-locality/light/selection.md
[variance]: ../../20261211-ising-c4-02-entropy/front/variance.md
[allow]: ../../20261211-ising-c4-05/energy/allowance.md
[balance]: ../../20261211-ising-c4-02-entropy/front/balance.md
