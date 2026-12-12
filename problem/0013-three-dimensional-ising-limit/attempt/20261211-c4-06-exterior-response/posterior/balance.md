# 完整环带和的分离二次矩

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 使用[二次水平展开 (1)–(4)](expansion.md)、[法向读数域 (1)–(2)、(9)](domain.md)、[投影 (1)–(2)、(5)](projection.md)与 05 [非定常测度 (1)][average]、[单点能量 (1)–(2)][potential]及其候选前提。$m$ 总质量可无穷，$\int b_X(1)dm(X)=1$。质量谱变量写成 $M$，以免混淆。水平动量 $k$ 的模为 $r$。

## 结论

在[投影稿](projection.md)的记号中，$q_a$ 为应力迹的逆质量平方波，$N_X=A B_X$，正高度的全二次权环带和为
$$
                  S_{a,X}(f)=e^{-aA}N_X(f)-2A q_{a,X}(f).
$$
令 $\bar L=\int L_X dm(X)$，$L_X$ 取[二次展开 (1)](expansion.md)的有号系数，另记 $c_0=\pi/12$。对任意两枚光滑紧支实面窗 $f,g$，支撑相距正，置
$$
               \mathcal I(f,g)=\iint\frac{f(x)g(y)}{|x-y|^4}
                                                    \,d^2x\,d^2y .
$$
则
$$
 \boxed{\begin{aligned}
   \int dm(X)\lim_{a\downarrow0}
                   (N_X(f),A q_{a,X}(g))
                       &=-\frac{2\bar L}{\pi}\mathcal I(f,g),\\
   \int dm(X)\lim_{a\downarrow0}
                   (N_X(f),S_{a,X}(g))
                       &=\frac{4\bar L}{\pi}\mathcal I(f,g),\\
   \int dm(X)\lim_{a,b\downarrow0}
                   (S_{a,X}(f),S_{b,X}(g))
                       &=\frac{8\bar L-4c_0}{\pi}\mathcal I(f,g).
 \end{aligned}}                                                     \tag{1}
$$
各极限逐条存在，且在 $L^1(m)$ 中收敛。末式不需固定 $a/b$。例如在此平均下，
$$
  \int dm(X)\lim_{a,b\downarrow0}
     \left[(S_{a,X}(f),S_{b,X}(g))
           -2(N_X(f),S_{a+b,X}(g))\right]
                      =-\tfrac13\mathcal I(f,g).
                                                                    \tag{2}
$$
式 (2) 的负号来自逆质量波的二阶能量，未把两份分离的真面读数当成独立变量。式 (1) 与[仿射转动稿 (8)](rotation.md)、[逆时间谱稿 (2)](spectrum.md)相比分别多一阶、两阶正时间生成元。

## 一份混合配对

暂略下标 $X$，令
$$
    E_X(t,k)=(N_X(k),U_{t,k})_k,\qquad
    J_X(a,k)=(N_X(k),\Lambda_k q_a(k))_k .
$$
$U_t$ 是迹点预测。正质量谱上 $\Lambda_k^2=M^2+r^2$，故
$$
         J_X(a,k)
             =\int_a^\infty E_X(t,k)\,dt+
                          r^2(N_X(k),\Lambda_k^{-1}q_a(k))_k .
                                                                    \tag{3}
$$
$M=0$ 在迹槽无原子。$r>0$ 时第二项有 $a\downarrow0$ 的极限，绝对值至多 $C r^2\mathfrak a_X(1/r)^2$，因为
$$
        \|\Lambda_k^{-1}q_a(k)\|_k^2
               \le \int (r^2+M^2)^{-3/2}d\rho_{0,X}(M)/2
               \le C r^{-2}\mathfrak a_X(1/r)^2
$$
且 $\|N_X(k)\|_k\le C r\mathfrak a_X(1/r)$。用到[投影稿 (7) 前](projection.md)的质量上盖和换单位，若需可缩小包络的幂。

记 $\alpha_X(t)=\mathfrak a_X(t)$。它有统一上盖且 $\sup_t\int\alpha_X(t)\,dm(X)<\infty$，由[三个动量 (5)](phase.md)及其证明。固定 $k\ne0$，在 (3) 扣去
$$
                r^2\int_a^1 L_{X_t}\frac{dt}{t},
                    \qquad 0<a\le1 .
                                                                    \tag{4}
$$
对不交的 $f,g$，水平谱反演时此项严格为零。由[二次展开 (2)](expansion.md)，把 $L_{X_t}/t$ 一项在 $t<1/r$ 处扣除后，误差在零点可积，上盖为 $C r^2(rt)^\epsilon\alpha_X(t)/t$。在 $t>1/r$ 时以[投影稿 (7)](projection.md)的指数质量估计或半群上盖，
$$
             |E_X(t,k)|\le C r^3 e^{-rt/2}\alpha_X(1/r)^2 .
$$
因此 (3) 减去 (4) 有逐点极限。一个对全部 $0<a\le1$ 的绝对上盖为
$$
      C r^2\left[
         \alpha_X(1/r)^2+
         \int_0^{1/r}(rt)^\epsilon\alpha_X(t)\frac{dt}{t}
          +\int_{\min(1,1/r)}^{\max(1,1/r)}\alpha_X(t)\frac{dt}{t}
                     \right].
                                                                    \tag{5}
$$
它逐条及在 $m$ 下的积分均为 $O_m(r^2(1+|\log r|))$。可乘任意两份 Schwartz 面窗的频率权取极限，给出 (1) 首行左边的存在与 $L^1$ 收敛。

计算平均符号。伸缩和旋转不变性给 $\int E_X(t,k)dm(X)=r^3 e(rt)$，其中 $e(s)=\bar L/s+O(s^{-1+\epsilon})$ 在小端，且在大端指数衰减。$\bar L$ 有意义由[二次展开 (1)](expansion.md)的上盖。第二项的平均极限由换元正好为常数乘 $r^2$。故所扣后的极限符号为
$$
                     r^2\big[C_*+\bar L\log(1/r)\big].
                                                                    \tag{6}
$$
确实在 $\int_{ar}^\infty e(s)\,ds$ 扣去的是 $\bar L\log(1/a)$，并非 $\bar L\log(1/(ar))$。这里所有配对可测，因正高度与正紧谱截断用实际面磁柱配对给出，$L_X$ 也可由 (2) 的单频极限恢复。

## 纯逆质量项

由正质量谱，
$$
      (\Lambda_k q_a(k),\Lambda_k q_b(k))_k
              =\tfrac12\int h_\tau(\sqrt{M^2+r^2})\,d\rho_{0,X}(M),
         \qquad h_\tau(v)=ve^{-\tau v},\qquad\tau=a+b.
$$
对分离 $f,g$，可在被积函数中减去
$$
             h_\tau(M)+\mathbf1_{M\ge1}\frac{r^2}{2M}h_\tau'(M).
$$
所得差在 $M\ge\max(r,1)$ 时至多 $C r^4/M^3$，因为 $|h_\tau'|\le C$，$|h_\tau''(v)|\le C/v$，且平方根的一次余项满足[二次展开稿 (4)](expansion.md)所用上盖。在剩余部分上盖可取 $C r^2/(r+M)$ 加 $C r^2\mathbf1_{1\le M\le r}/M$。这些函数与 $\tau$ 无关。

逐条用 $\rho_{0,X}([0,l])\le C l$。平均后有
$$
                   \int dm(X)\,\frac{d\rho_{0,X}(M)}2=c_0\,dM ,
                       \qquad c_0=\pi/12 .
$$
由[单点能量 (2)][potential]，左边的 Laplace 变换在 $u>0$ 恰为 $\pi/(12u)$，以正测度唯一性得之。上述上盖与这两种测度的积分均为 $O(r^2(1+|\log r|))$。故扣项后可用支配收敛，平均极限符号为
$$
 \begin{aligned}
        c_0\int_0^\infty
          \left(\sqrt{M^2+r^2}-M-\mathbf1_{M\ge1}\frac{r^2}{2M}\right)dM
                    =c_0 r^2\left[C_{**}+\tfrac12\log(1/r)\right] .
 \end{aligned}                                                      \tag{7}
$$
右端只需换元 $M=rv$，常数 $C_{**}$ 为 $r=1$ 时的积分值。

## 水平反演

在 $x\ne0$，$\log(1/r)$ 的二维逆 Fourier 核为 $1/(2\pi |x|^2)$。例如使用
$$
             \log(1/r)=\tfrac12\int_0^\infty
                          (e^{-s r^2}-e^{-s})\,\frac{ds}s ,
$$
把第一项以平面热核反演，第二项支在原点。可以先对 $s$ 作两端截断，绝对值受 $|\log r|$ 支配。再作用 $-\Delta$，得到 $r^2\log(1/r)$ 的原点外逆 Fourier 核为 $-2/(\pi |x|^4)$。由 (6) 得 (1) 首行，由 (7) 得
$$
            \int dm(X)\lim_{a,b\downarrow0}
                       (A q_{a,X}(f),A q_{b,X}(g))
                              =-\frac{c_0}{\pi}\mathcal I(f,g).
$$
按[能量域 (9)](domain.md)，$\int(N_X(f),N_X(g))\,dm=0$，加正时间的配对由该稿的 $L^2$ 上盖在 $L^1(m)$ 中收敛。展开 $S_a=e^{-aA}N-2Aq_a$ 即得 (1) 的后两行。注意两个交叉项都用 (3) 在总高度 $a+b$ 的值，不需分别把 $N$ 的逼近误差乘一份可能发散的范数。

**范围与版本**　(1) 只用两支撑分离时消去的零阶、二阶局部项。如果两窗重叠，原来三份极限不能据此不经扣项直接使用。$\bar L$ 的值和符号仍待确定。所用二次展开 8c3736783f6b、真面能量域 f35ff6e4ed39、投影 3890173803ff、05 单点能量 7b461bd8b6f6。

[average]: ../../20261211-ising-c4-05/average.md
[potential]: ../../20261211-ising-c4-05/energy/potential.md
