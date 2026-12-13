# 大推进的纵向能量测量

Lacia。固定题定模型任一条实际磁切线。取 05 [势 (1)][potential]、[锐时能量 (1)–(4)][limit]、[强推进 (1)、(3)][strong]（Git blob 60d8adc37bfb、c470db528173、b4020a07b519）和 08 [局域应力 (1)–(4)][stress]（f0ebc07f1990）及各自的候选前提。这里不假定存在作用在该切线上的伸缩群。只用三个**纵向**惯性系，各有自己的正梯度型。

## 记号

取 $2\,du\,dv-dy^2=dt^2-dx^2-dy^2$，$v=(t+x)/\sqrt2$。物理时间和第一空间坐标的平移酉是 $e^{itD+ixP}$，其中 $D=(b+a)/\sqrt2$、$P=(b-a)/\sqrt2$，$a,b$ 分别配 $u,v$。$U_\lambda=e^{i\lambda B}$ 实现 $\mathcal L_\lambda$，使 $v$ 放大 $e^\lambda$，$u$ 缩小 $e^{-\lambda}$。写
$$
 \begin{aligned}
   n_\lambda&=(\cosh\lambda,\sinh\lambda,0),&
   D_\lambda&=D\cosh\lambda+P\sinh\lambda,\\
   t_\lambda&=t\cosh\lambda-x\sinh\lambda,&
   x_\lambda&=x\cosh\lambda-t\sinh\lambda,\\
   J_L&=U_{-\log L},\quad E_L=L+D,\qquad L\ge1,&
   \mathcal T_\lambda(F)&=\int F(t,x,y)T(n_\lambda,n_\lambda)(t,x,y)\,dt\,dx\,dy .
 \end{aligned}
$$
这里 $J_L^* b J_L=Lb$，$J_L^*aJ_L=a/L$。对 $F\in C_c^\infty$ 写
$$
       [F](y)=\int_\mathbb R F(t,-t,y)\,dt,\qquad
       m_\lambda(F)=\int\sup_{x_\lambda,y}
                   |F\circ\mathcal L_\lambda(t_\lambda,x_\lambda,y)|\,dt_\lambda .
$$
$\mathcal D_\infty=\bigcap_{k\ge1}\operatorname{Dom}(1+D)^k$。光荷 $H_g=b\int g(Y+z)\,\mu(dz)$ 取实际横坐标，真空上置零。一切 $H_g$ 保 $b$ 谱带且强交换。

## 三个估计

固定光滑实窗，记为型和其在光滑域上的作用。若 $0\le F\le\zeta(t_\lambda)$、$\zeta\ge0$、$\int\zeta=1$，则
$$
 \boxed{\quad
    -o(1) E_L\le \mathcal T_\lambda(F)
                \le D_\lambda+o(1)E_L \qquad(L\to\infty).
        \quad}                                                       \tag{1}
$$
且在同一带内同时比较多枚互不相交窗时，可以将其和直接代入。对实或复窗，
$$
 \boxed{\begin{aligned}
   \limsup_{L\to\infty}
      \|E_L^m \mathcal T_\lambda(F) E_L^{-m-1}\|
          &\le C_\lambda m_\lambda(F) \qquad(m=0,1,2,\ldots),\\
   L^{-1}J_L^*\mathcal T_\lambda(F)J_L z
          &\longrightarrow e^{2\lambda} H_{[F]} z/\sqrt2
                                     \qquad(z\in\mathcal D_\infty)
                     \quad\text{普通强收敛}.
 \end{aligned}}                                                       \tag{2}
$$
先固定窗后送大推进。首行的下阶误差可以依赖全部固定半范数。特别没有在变窗时使用对势的逐点压制。

## 能量型及能量图

先用 $\lambda=0$。在每个时刻按 05 锐时能量式，$T_{00}$ 的主项是用该时刻的空间窗加权的真面梯度平方，势余项于 $E_L^{-1/2}$ 两槽间范数为 $O_F(L^{-1/2})$。这是在势 (1) 取 $\delta=L^{-1/2}$ 后极化。在相应时刻的真面能量表示中，梯度平方是非负算子值测度，总和为 $D$。积分即得 (1)，也给出 $E_L^{-1/2}\mathcal T_0(F) E_L^{-1/2}$ 的范数上盖 $m_0(F)+o(1)$。一般 $\lambda$ 先共轭，再用 $e^{-|\lambda|}D\le D_\lambda\le e^{|\lambda|}D$。

令 $Y_L=E_L^{-1/2}\mathcal T_\lambda(F)E_L^{-1/2}$。各阶 $\operatorname{ad}_D^k Y_L$ 一致有界，因只需对时间窗微分。特别
$$
       \|[E_L^{1/2},Y_L]E_L^{-1/2}\|
                         \le C L^{-1}\|[D,Y_L]\| .
$$
用平方根的预解积分，上盖是 $C L^{-1/2}\int_0^\infty r^{1/2}(L+r)^{-2}dr$ 乘交换子范数。故可把半阶权全移到右边，得 (2) 首行的 $m=0$。整数阶再用 Leibniz 公式，每次打在测试窗上多出一份 $E_L^{-1}$。同样的计算适用复窗。

## 真空以外的强极限

对 $\lambda=0$，先算 $t=0$ 的空间窗 $f$。05 强推进 (1)、(3) 给
$$
 \left\|(1+D_L')^{-1/2}
   \left(L^{-1}J_L^* T_{00}(0,f)J_L z
                    -H_{f(0,\cdot)}z/\sqrt2\right)\right\|\to0,\qquad
        D_L'=J_L^* D J_L/L=(b+a/L^2)/\sqrt2 .                         \tag{3}
$$
确实 $Q_{\epsilon,f}$ 有强极限 $G_{f(0,\cdot)}$，$\epsilon=1/L$，右侧槽的 $(D_L')^{1/2}$ 在 $z$ 上强收敛，左侧的比值 $(D_L'/(1+D_L'))^{1/2}$ 是有界强收敛乘子。允许输入在 $1+D$ 的半阶图中强变动。到任意固定时刻 $t$ 先把 $\exp(itD)$ 写成 $\exp(itP)\exp(i\sqrt2 t a)$，第一项将 $f$ 改为 $f(\cdot-t,\cdot)$，第二项在搬回后是 $\exp(i\sqrt2 t a/L)$。所以实际测量的是 $f(-t,\cdot)$。在时空测试上用支配收敛，(3) 得到 $H_{[F]}$ 的版本。

现在时间已经涂抹，(2) 首行使左侧第一项在 $1+D_L'$ 的任意固定整数图中一致有界。限制到 $D_L'\le A$ 可由 (3) 解除负图，在补上首项尾任意幂小，目标波的尾由 $D_L'\le D$ 及该波固定而趋零。故是普通强极限。最后沿 $x$ 的推进互相交换，
$[\ F\circ\mathcal L_\lambda\ ]=e^\lambda[F]$，
$U_\lambda H_g U_\lambda^*=e^\lambda H_g$，从而得到 (2) 次行。对 $T_{0x}$ 用两枚 $\lambda=\pm\ell$ 的差除以 $4\sinh\ell\cosh\ell$，所得强极限与 $T_{00}$ 完全相同。

[potential]: ../../20261211-ising-c4-05/boost/potential.md
[limit]: ../../20261211-ising-c4-05/boost/limit.md
[strong]: ../../20261211-ising-c4-05/boost/strong.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
