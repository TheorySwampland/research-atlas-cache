# 两份半光线的近对数平方截断

采用 06 的[光线段 (1)–(8)][segment]、[半光线 (1)–(7)][ray]及其全部上游条件。沿用该稿的 $b>0,D=(a+b)/\sqrt2,m,M,q$ 和 $w_q(d)=A_q^l V_q(d)$，其中 $l=\cos,\sin$，$d=s^2/q^2$。负图 $E^{-41}$，$E=1+D$。记 $I_t=\{v n:v\text{ 在 }0,t\text{ 之间}\}$。采用实测试，传播相位 $e^{ibv}$。以下在 $d$ 位于 $(0,1)$ 或 $(1,\infty)$ 内任一紧段上一致。

## 结论

令 $1\le\omega(q)\le \log q$，可任意缓慢趋于无穷。给定 $A>0$，取足够大的固定 $K,C$，令
$$
      N=\lceil K\log q\rceil,\qquad
      \epsilon=(N\omega(q))^{-1},\qquad
      T=C N^2\omega(q),\qquad
      F_\sigma(b)=\left(\frac{-i\sigma b}{\epsilon-i\sigma b}\right)^N .
$$
对 $\sigma=\pm1$ 均有一份真实局域波 $Y_q^\sigma$，使
$$
  \boxed{\begin{aligned}
    &\|E^{-41}(Y_q^\sigma-F_\sigma(b)\, ib\,w_q(d))\|
                  \le C' q^{-\eta},\\
    &\widehat h\,Y_q^\sigma\in V_X(Q_{r+C'q^{-3/10}}+I_{\sigma C'T})
             \qquad(h\in C_c^\infty(Q_r;\mathbb R)).
  \end{aligned}}                                                     \tag{1}
$$
这里 $\eta>0$ 可取 06 半光线稿中线段合成与基极点给的共同幂稍减小；额外的低 $b$ 误差和截核费用可小于 $q^{-A}$。若
$$
             u_q=\frac{w_q(d)-a_q\Phi}{r_q},
       \quad \Phi=J1,\quad |a_q|\le q^B,\quad r_q\ge q^{-\eta'},
       \quad\|\mathbf1_{M\le L}u_q\|\le C(1+L)^B                    \tag{2}
$$
对固定 $0<\eta'<\eta$ 成立，$a_q$ 实，则 $ib\widehat h u_q$ 在任意固定图内到两份 (1) 实空间的距离均为
$$
        O_h\big(q^{-\eta+\eta'}+\omega(q)^{-1}\big) .                \tag{3}
$$
因此一般只需 $(\log q)^2$ 乘任意慢散的因子。若先给精度，只取充分大的固定 $\omega$ 即可。$d=1$ 用 06 [等虚度 (2)](../../20261211-c4-06-exterior-response/jet/pole.md)直接处理。

## 有限阶截断

用一份固定实光滑紧支台阶，支在 $(-3/4,3/4)$，在 $[-1/2,1/2]$ 恒一，介于零和一之间。卷积 $N$ 份支在 $[-1/(8N),1/(8N)]$ 的光滑概率窗，得到 $\chi_N$，可取偶且在正半轴递减。将每次导数落到一份不同的窗，得
$$
   \|\chi_N^{(k)}\|_1\le C_0(C_0 N)^k,\quad k\le N,\qquad
                   \|\chi_N'\|_1\le C_0.
$$
特别是 $\chi_N'$ 在零附近为零。置 $c=(d-1)^{-1},s_0=\sigma\operatorname{sgn}(c)$，令 $u\in[0,1]$。按[半光线稿 (3)][ray]在有向积分中分部给
$$
  \left|b\int_0^{s_0T}\chi_N(t/T)e^{it b(c+u)}dt
                      -\frac i{c+u}\right|
       \le C_d\min\left(1,\frac{(C_d N)^N}{(Tb)^{N-1}}\right).
$$
当 $b\ge\epsilon$，$Tb\ge C N$，取 $C$ 大使右端为 $O(2^{-N})$。当 $b\le\epsilon$，$|F_\sigma|\le2^{-N/2}$。乘上 $F_\sigma$ 后，整个 $b$ 轴有共同指数小量。代回 06 半光线稿 (4) 时，付 $Cq^\delta b$，$b$ 小端的平方对 $db\,dk/b$ 和 $E^{-82}$ 可积。取 $K$ 足够大即得所需任意幂。合成误差在乘 $F_\sigma$ 前只付长 $T$，常数项只需 $\|\chi_N'\|_1$ 的上盖。此处 $T\le q^{1/20}$ 对充分大 $q$ 成立。

## 单侧滤波

$F_\sigma$ 是实测度
$$
        (\delta_0-\nu_{\sigma,\epsilon})^{*N},\qquad
        \nu_{\sigma,\epsilon}(dv)=
           \mathbf1_{\sigma v>0}\epsilon e^{-\epsilon |v|}\,dv
$$
的 Fourier 变换。总变差无须一致有界。在 $|v|>T$ 上由 $e^{\epsilon |v|/2}$ 的矩作上盖，总变差至多
$$
                          3^N e^{-\epsilon T/2}=3^N e^{-C N/2}.
$$
故先以完整乘子作用，普通谱范数代价至多一，再截去远尾。未卷积的真波在给定负图中只付 $C(1+q^\delta)$，由前节第一项的分部界及 06 线段合成上盖得到。截测度保留的支撑仅再沿同侧增加 $T$。在 (2) 情形还要卷积被减去的局部导数波 $a_q ib\Phi$，多项式费用由同一指数尾支付，增大 $C$ 即可。这样得到 (1)。

最后，$|F_\sigma(b)-1|\le\min(2,N\epsilon/b)$。撤去时乘 $b$ 后误差一致至多 $1/\omega(q)$。在 (2) 的质量上盖下，任意固定时空 Schwartz 窗的外积分可用
$ db\,dk/b=d^2\mathbf p/\sqrt{M^2+|\mathbf p|^2}$，径向密度有共同常数上盖。对任意固定能量图求和即得 (3)。

## 这类单侧滤波的限制

若核的乘子为上半平面内模至多一的解析函数 $G_q$，实轴 $\sup_{|b|\le a_q}|G_q(b)|\le q^{-c}$，$a_q\le1$，且在正实轴局部几乎处处趋一，核为实，则
$$
                        a_q\log q\longrightarrow0 .                \tag{4}
$$
确实共轭对称给负半轴同样收敛。由有界调和函数的 Poisson 表示，$G_q(i)\to1$。而对数模的次调和上盖给 $\log|G_q(i)|\le-(2c/\pi)\arctan(a_q)\log q$。所以若只靠独立单侧收缩消去 $|b|\lesssim(\log q)/T$ 的统一误差，需 $T/(\log q)^2\to\infty$。这只是这一类单侧核的限制，不是所有半光线近似的下界。

[segment]: ../../20261211-c4-06-exterior-response/jet/segment.md
[ray]: ../../20261211-c4-06-exterior-response/jet/ray.md
