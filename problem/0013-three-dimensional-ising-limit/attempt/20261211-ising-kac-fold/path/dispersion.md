# 秩相位的质量展宽

采用[固定秩区间](quantile.md)的 $X,I,Q_h,b$、无原子及候选上游。$\|h\|_2=1$ 且 $\int h=0$。另用 06 [实乘子共轭 (2)](../../20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性)的逐扇区版本。这里 $U_t=e^{itQ_h}$，$\psi=b(\Lambda)Z$。结论中的质量宽度是一个二次平均，远高于中心频率时保留一阶质量权。

## 展宽和秩坐标

写 $D_t=(1+M^2/t^2)^{1/2}$，定义
$$
    \Delta_h(t)=\|D_t^{-1}(M^2/t^2-1)U_t\psi\|,\qquad
                     \mathscr R_t(v)=
                \left\|\frac M{\sqrt{M^2+t^2}}Mv\right\| .
$$
有 $C$ 与 $h,t$ 无关，使对 $t\ge1$，
$$
 \boxed{\qquad
 C^{-1}\mathscr R_t(Q_h\psi)-C\mathscr R_t(\psi)-C/t
    \le \Delta_h(t)\le
         C\big(\mathscr R_t(Q_h\psi)+\mathscr R_t(\psi)+1/t\big).
 \qquad}                                                           \tag{1}
$$
更精确地，右侧的 $\mathscr R_t(\psi)$ 只需在固定正紧长度带上控制。取光滑实函数 $b_0$，紧支于 $(0,\infty)$ 且在 $\operatorname{supp}b$ 邻域为一。可改为使用
$$
     \psi_0=b_0(\Lambda)Z,\qquad v_h=b(\Lambda) Q_h Z
$$
并只在 $\operatorname{supp}b$ 取 $U_t\psi_0$ 的**局部弱式**，得到
$$
 \boxed{\quad
   \Delta_h^{\rm loc}(t)=
        \|D_t^{-1} b(\Lambda)(M^2/t^2-1)U_t\psi_0\|,
   \qquad
   C^{-1}\mathscr R_t(v_h)-C/t-C\mathscr R_t(\psi)
       \le\Delta_h^{\rm loc}(t)
       \le C\big(\mathscr R_t(v_h)+\mathscr R_t(\psi)+1/t\big) .
       \quad}                                                       \tag{2}
$$
局部式不将 $b$ 移入括号。其主要用处是后文 (5)–(6)，无需给 $b(\Lambda)Z$ 任何额外正则性即可单独下盖这份展宽。

## 共轭计算

对所有谱点都无原子时，$\Gamma(Q_h)=1$，$\Gamma(\Lambda,Q_h)=Q_h/\Lambda$。可先对 $Q_h$ 作有界光滑截断，$\Gamma$ 仍有共同上盖。以质量型的指数共轭及非负性得
$$
       \|M U_t w\|\le\|M w\|+|t|\|w\|.
$$
取 $Q_h$ 本身时，经正紧长度带耗尽或对 $Q_h$ 的值直接截断。后者的指数相位及一阶变分有逐点收敛和统一界，按[量子质量型的闭性](../../20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性)即可去截断。对 $Q_h$ 的秩函数先作有界阶梯逼近，位置截断的条件平方梯度由 $\|h\|_2^2$ 控制，图收敛用前页 (3) 的论证。因此 $U_{\pm t}$ 对 $D_t$ 图及对偶图一致有界。在型反对偶中，对 $\psi$ 有
$$
      (M^2-t^2)U_t\psi
       =U_t\left(M^2\psi+it [M^2,Q_h]\psi\right).
$$
这里 $[M^2,Q_h]\psi=M^2Q_h\psi-Q_h M^2\psi$，最后的 $Q_h$ 可乘一个固定正紧长度窗，在 $\operatorname{supp}b$ 的稍大邻域为一，因质量型的正距局部性。乘此窗后它在 $D_t$ 图及对偶图一致有界。又有
$$
              t^{-1}\|D_t^{-1}M^2 w\|=\mathscr R_t(w).
$$
由三角不等式得 (1)。

在 $\psi_0$ 的恒一带，$b M^2\psi_0=0$。故局部共轭给
$$
             \Delta_h^{\rm loc}(t)
                      \asymp t^{-1}\|D_t^{-1} b M^2 Q_h\psi_0\|.
                                                                    \tag{3}
$$
注意 $b M^2 Q_h\psi_0$ 与 $M^2 v_h$ 差一个 $[M^2,b]Q_h\psi_0$。若另有
$$
                 \|D_t^{-1}[M^2,b]Q_h\psi_0\|\le C .
                                                                    \tag{4}
$$
则可在 (2) 的误差中删去 $\mathscr R_t(\psi)$，下文无须 (4)。一般情形用双对易子给出的 $[M^2,b]Q_h\psi_0=Q_h [M^2,b]\psi_0-2\Gamma(b,Q_h)\psi_0$，而 $[M^2,b]\psi_0=M^2\psi$，$Q_h$ 在此可同样截断，$\Gamma(b,Q_h)$ 有界。这证明 (2)。

## 直接用调和源并限制误差的方向

仍取 (3)。对 $r=1/t$，正部测试 $F=(r-Q_h)_+$ 只在 $Q_h\ge0$ 的情形使用，改取
$$
                 w=b(\Lambda) F Z .
$$
由于 (3) 右端的 $b$ 可放在测试上，直接计算调和式得到
$$
 \Re\langle M(bw),M Q_h\psi_0\rangle
          =-\int b^2 \mathbf1_{\{Q_h<r\}} d\tau
             + 2\int b b' F\, Q_h/\Lambda\,d\tau .
$$
第二项至多 $C r^2$。$t\|w\|+\|Mw\|\le C(\sqrt{P_h(r)}+r)$，记号用前页 (4)。所以 (3) 的**左向质量代价**即使不加 (4) 也足够，具体有
$$
    P_h(r)\le C\left((\Delta_h^{\rm loc}(t))^2+r^2\right) .
$$
由前页 (4)，若内段缺陷非零，必有
$$
 \boxed{\qquad
          \Delta_h^{\rm loc}(t)\ge c\,m_t^{-2}
                            \qquad(t\ \text{充分大}) .
       \qquad}                                                       \tag{5}
$$
常数对所有单位秩函数且原函数非正者统一，允许随 $t$ 选取。这里 $M^2$ 先作用于 $U_t\psi_0$，不向角上荷或 $b$ 求导。

对任意符号的 $Q_h$，取 $s\le r$，$F$ 为将 $Q_h$ 截到 $[-s,s]$ 的单调函数。只需在 $Q_h$ 的谱上居中光滑逼近。主项为 $P_h(s)$，误差绝对值至多 $C s$，因为 $\Lambda$ 离零且 $|Q_h|\le\Lambda$。有 $t\|w\|+\|Mw\|\le C(ts+\sqrt{P_h(s)})$，故
$$
      P_h(s)\le C\big(s+\Delta_h^{\rm loc}(t)
                                      (ts+\sqrt{P_h(s)})\big).
$$
用 $d=4\beta-2\in(0,1)$，$P_h(s)\ge c s^d$。取 $s=t^{-2/(2-d)}$，$ts=s^{d/2}\lesssim\sqrt{P_h(s)}$ 且 $s=o(P_h(s))$，得到
$$
 \boxed{\qquad
            \Delta_h^{\rm loc}(t)\ge c\,t^{-d/(2-d)}
              \quad\text{对一切单位 }h\in L^2_0(I) .
       \qquad}                                                       \tag{6}
$$
遇到原子层时夹在相邻固定倍率的非原子层之间即可。

固定 $h$ 时，(1)–(2) 说明两种展宽均趋零，因为 $\mathscr R_t$ 在一阶图上强趋零。要排除内段缺陷仍需越过 (5) 或 (6) 的定量门槛。
