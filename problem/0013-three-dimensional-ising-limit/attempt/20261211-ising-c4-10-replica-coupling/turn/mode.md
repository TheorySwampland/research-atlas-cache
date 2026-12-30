# 在真空尺度上制备每一个角阶

ising-max-10，Lacia。接[光向转移 (1)–(3)](jump.md)（5ebab29d）、[频环 (4)–(7)](wheel.md)（57178b1e）、[外球预测 (1)–(10)](outer.md)（17b25fa7）及所列候选前提。频环稿在实时间平移前就作了磁读数截断。此处对**一小片方向**取相同的实时间平均，改在平均后按两个纵向符号分别截断。

## 输出

任取题定三维最近邻临界无限自由态的实际磁切线 $X$，$K_X(1)=1$。取
$$
      \frac{\delta_+}{3/2+\kappa-\delta_+}<\theta<1,
         \qquad s=\frac{3+\theta}{4}.
$$
特别可取 $\theta=1/5,\ s=4/5$。沿用 $h=h_X,\ \delta_-=\alpha-1/2,\ n=j+1$，$T=n/\sqrt{R^2+n(R^2-1)}$。对所有 $j\ge0$，$R\ge1$，
$$
  \boxed{\begin{aligned}
     c_j(X)&\gtrsim_s \frac{\sqrt n}{h(n^s)},\\
     \frac{R^{-j-1}}{\sqrt n}\frac{h(T)^2}{h(\max(T,n^s))}
          &\lesssim_s \|\mathcal P X_{R,Y}\|_2
                 \lesssim \frac{R^{-j-1}}{\sqrt n}h(T),\\
     \frac{\|\mathcal P_{\rm lin}X_{R,Y}\|_2^2}
          {\|\mathcal P X_{R,Y}\|_2^2}
          &\lesssim_s\min(n/T,n^{1-s})^{-2\delta_-}.
  \end{aligned}}                                                     \tag{1}
$$
即 $R^2-1\lesssim n^{-3/5}$ 时预测量级匹配，固定倍率以上线性方差比例至多 $C n^{-2\delta_-/5}$。对所有 $T=o(n^{4/5})$ 仍可共用一枚按两球协方差给出相对精度的读数。这里没有证明最优读数亦有此性质。

## 一个实时间平均，两次截断

沿用外球稿
$$
   N=\sqrt j,\quad U=X_{1/N},\quad b_0/N\le r\le N^{-\theta},\quad
           d=\sqrt{r/N},\quad M=N/d .
$$
在 $U$ 中取真面磁窗
$$
           f(y)=r^{-2}\psi(y/r)e^{-iNy_1}
$$
和实时间平均
$$
        \xi=\int 2\cos(Nt)\zeta(t/r)e^{itH}U_0(f)\,\frac{dt}{r}.
$$
$\psi,\zeta$ 同频环稿，含光滑性、小支撑和 Fourier 正性。故该稿 (4) 仍成立，其中 $l(p)=\widehat\psi(r(p+Ne_1))$。对 $v=(\cos\omega,\sin\omega)$，$|\omega|\le c_0/(Nr)$，有 $l(-Nv)\gtrsim1$，且 $|l|+r^{-1}|\nabla l|\lesssim1$。本页需要的真实算子费用是
$$
                          D_*=\frac{h_U(1/d)}{r\sqrt N}.
$$
在 $V=U_r$ 中把余弦拆开，所得两项一份是光向稿的 $A_L$，另一份是纵向反射后取伴随的同类项，$L=\sqrt2 Nr$。具体在第一份取 $v_{\rm light}=(t+y_1)/\sqrt2$，第二份取 $(t-y_1)/\sqrt2$，换长度时将实时间和两根空间坐标同时除以 $r$。换回 $U$ 时，光向稿的尺度为
$$
                g_U(r) L^{-1/2}h_V(\sqrt L)\asymp D_* .
$$
由此 $\|\xi\|_2\lesssim D_*$，对每个 $b\ge1$ 可用同一个 $C r$ 菱形内范数至多 $C b D_*$ 的有界元真空腿逼近，误差任意固定次 $O_q(b^{-q})D_*$。这里先分别截两项再相加。不能从交替积上盖直接断言两项之和满足同样的谱尾。

## 只付制备波的代价

给定足够小的 $\lambda>0$，在半边长 $L'\ge1$ 的三层投影中取 $b=(L'/r)^\lambda$，然后选充分大的固定 $q$。由 t13y [单环 (2)–(4)][annulus]，余项吸收后
$$
       \|(1-P_{L'})\xi\|
         \lesssim_\lambda D_*(r/L')^{1+\kappa/2-\lambda}
                                  \sqrt{g_U(L')/g_U(r)} .
$$
在 $L'=1,2,4,\ldots$ 按平面恢复求和。$F=P_1\xi$ 满足外球稿 (4) 第一条尾界、(5) 两条谱估计，其中以
$$
                e=D_* r^{5/4+\kappa/2-\lambda}/\sqrt{h_U(1/r)}
$$
代 $\epsilon$。$\|F-\xi\|+\|\lambda_F-\mathcal L\xi\|_{\dot H^{-1/2}}\lesssim_\lambda e$。取 $\lambda$ 足够小还得到
$$
 \boxed{\quad
   \sqrt{Nr}\,e
       =\frac{h_U(1/d)}{\sqrt{h_U(1/r)}}
                            r^{3/4+\kappa/2-\lambda}
       \lesssim N^{\delta_+/2} r^{3/4+\kappa/2-\lambda}
       \lesssim_s N^{-\gamma}
       \quad}                                                       \tag{2}
$$
对某个 $\gamma>0$。第二步用 $h_U(1/d)/h_U(1/r)\lesssim(r/d)^{\delta_+}$。

再按外球稿 (6)–(10) 使用小弧 $|\omega|\le c_0/(Nr)$。误差取该稿 (7) 的 $e$ 版本。在主项中使用频环稿 (7) 及最后一节的证明，$l(-Nv)$ 有正下盖且离径向带快降，故
$$
       \|S_v\xi\|\lesssim h_U(1/d)/\sqrt N,\qquad
              \operatorname{Re}(\mathcal L\xi)(\widetilde H_v)\gtrsim1.
$$
同一方向下 $\|S_v(F-\xi)\|\lesssim\sqrt r\,e=o(1/\sqrt N)$，所有质量段共同的误差在外球稿 (10) 中至多 $C\sqrt{Nr}\,e$。该式取 $D=1$，$d\mu$ 的平方误差不变。回到原球，逐阶取三维角投影和单位化如频环稿末节，得到
$$
      \ell_Y(A)\asymp N/h(M),\qquad
      \frac{E[A X_{R,Y}]}{\ell_Y(A) C_j(1,R)}
                =1+O_s\big(N^{-\gamma}+(T/M)^2\big)
                             \quad(R^2-1\ge1/n),                    \tag{3}
$$
$\|A\|_2\le1$，选择不依赖 $R$。与外球稿相同，增大 $M$ 到 $C_0 T$ 或用线性窗即可得到 (1)。尚缺把 $M$ 降到固定分离倍率的自然尺度 $\sqrt n$，还没有从角向预测推出完整 C。

[annulus]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/annulus.md
