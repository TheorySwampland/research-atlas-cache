# 首作用不可见时的二次检验

接[高能量影子 (1)–(7)](lrslot.md)及其纸面候选条件。以下另需
$$
       p=3-h,\qquad 1<\gamma=2p<\lambda,\qquad
                           h<(3+\lambda)/2 .
$$
即 $3-\lambda/2<h<(3+\lambda)/2$。这个区间只有 $\lambda>3/2$ 时才非空。作用表上界取 $K=h$。取固定端单位分离应力对 $F$，记 $O=O_{v_h}$，$v_h\ne0$。

## 1　全空间二次响应

定义固定端张量
$$
 \mathcal B(F)=\frac12\lim_{\rho\downarrow0,\,T\to\infty}
   \int_{\Omega_{\rho,T}^2}\!
    \big(\langle F O(y) O(z)\rangle
             -\langle F\rangle\langle O(y)O(z)\rangle\big)\,dy\,dz,
 \qquad
 \Omega_{\rho,T}= B_T\setminus\bigcup_i B_\rho(x_i).
                                                                  \tag{1}
$$
这里先合并两项再积分。此极限存在，不宣称裸核在全空间绝对可积。以 $\mathcal R$ 表本征值的任意固定线性组合，在 $(1,1,1)$ 上为零。结论为
$$
\boxed{\quad
 \mathcal R\mathcal F_X(r)=
    \sum_{p_k\le\gamma}r^{p_k}\mathcal R I_{v_k}(F)
                      +r^\gamma\mathcal R\mathcal B(F)+o(r^\gamma).
       \quad}                                                     \tag{2}
$$
因而在此子段，即使最高作用本身的两应力三点全零，仍可在固定端上用两应力两标量检验真实斜角等号，无需射线远端的任何凝聚量。

证明。先在固定 $\rho,T$ 时，以离作用有正距的内球面代表读两个应力。二次归一倾斜导数正是 (1) 去掉 $1/2$，因标量在真空居中。两作用碰撞余项以 $C_{\rho,T}|y-z|^{e-2h}$ 控制，取 $e<\lambda$、$2h<3+e$；这是[空带稿第 2 节](krslot.md)的二标签情形，合团后已减真空，故可取积分。按[空档估计 (5)](lrslot.md)将两标签独立分档，去掉 $r^\gamma$ 后各档上盖
$$
              C(\max(1,l_1,l_2))^{-\lambda}(l_1 l_2)^p .
$$
该估计对固定端真实应力也成立，可先用该文的 $Y_{\epsilon,x}$，固定档组后传到各端固定正距并令 $\epsilon\to0$。此时作用不碰球面，故二次响应也传极限。上盖近端按 $p>0$ 可和，远端按 $2p<\lambda$ 可和。任意截断壳的径向子环都可使用，得 (1)。同一个可和级数适用于 $\epsilon\to0$ 和 $R\to\infty$ 同时进行时的小磁窗二次系数，最内档以 $\epsilon$ 标长、归入可比的二幂档即可。

重做[大域选择](lrslot.md)第 2、4 节。取 $\gamma<e<\lambda$，$\gamma/e<\xi<1$。在 $R=r^{-\xi}$ 内密度误差可换成 $O(R^{-e})$。确实先按[真实内核 (2)–(3)](krgibbs.md)在半径 $R/2$ 的壁取一致有界偶密度，传至固定球时是 $\mu_r$ 的真空传递，物理尺寸 $rR\to0$，由[完整短端偶率](frgraph.md)第 2 节可用 $e$。取 $M$ 使全部小窗误差为 $o(r^\gamma)$，再取 Taylor 阶数。每个固定档组的总权 $\tau=\sum_i p_{k_i}$ 若大于 $\gamma$，则求和上盖是对数幂乘 $r^\tau\max(1,R^{\tau-\lambda})=o(r^\gamma)$，因 $\lambda>\gamma$。二阶只留下两次最高能量，恰为 (1)。所有一次项 $p_k\le\gamma$ 均有 $k\ge\lambda>\gamma>1$ 且 $k>3/2$，远端尾乘 $r^{p_k}$ 至多 $C r^{p_k} R^{p_k-\lambda}=o(r^\gamma)$，用空档上盖即可。故乘 $u_r^2$ 的张量有该展开，另加固定端常数。按该文第 6 节 $u_r^2=1+O(r^{1+\delta})$，对 $\mathcal R$ 的作用误差至多 $O(r^{1+\delta+p})=o(r^\gamma)$，得 (2)。

## 2　取等时的固定端数值

设 $D_X$ 全轴取等。用[首能量识别](frgraph.md)与[点代表 (3)](drpoint.md)，
$$
 \lim_{r\downarrow0}r^{2h} b_X(r)=b_0=\|p v_h\|^2>0,\qquad
 z_0=\left(\frac16+\frac1{2(3-\gamma)}\right)b_0 .
$$
首式也可直接把两枚迹投至相隔的可比小球面，换单位后用最高层强极限，较低层有严格余幂。由[全轴公式 (1)](kequal.md)有
$$
        Z\sim z_0 r^\gamma,\qquad
        T\sim\frac{2z_0}{2-\gamma}r^\gamma .
$$
所以 (2) 中每个 $p_k<\gamma$ 都必须在两应力上不可见，因 $\mathcal D I_{v_k}$ 消失即不可见，按[影子与轴守恒](lrslot.md)第 5 节，同一证明允许 $0<p_k<2$ 且 $k>3/2$。在临界次序令
$$
              W=\mathcal B(F)+ I_{v_{3-\gamma}}(F)
$$
无相应作用时第二项为零。以 $W_Q,W_P,W_V$ 记其本征值，必有
$$
      \boxed{\quad W_Q-W_P=W_P-W_V
                    =\frac{4-\gamma}{2-\gamma}\,z_0>0 .\quad}     \tag{3}
$$
两个等号来自同一个取等要求，未断言代数独立。若 $3-\gamma$ 不在作用表内，则仅以固定端的一个二次型检验 (3)。尚未证明该型的符号或大小排除所需数值；尤其不能把 (1) 的连通差当作正测度。

