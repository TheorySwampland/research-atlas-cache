# 零纵向转移的剪切读数

沿用[磁位置的 Stieltjes 表示 (1)–(9)](stieltjes.md)及其全部单切线候选输入。这里只在磁质量 $N$ 与磁预解式参数 $\lambda$ 的正紧片上测试。保持应力质量 $M$ 与磁质量 $N$ 分开，$\rho=\rho_X$ 表单磁谱。置
$$
             r=M^2,\qquad t=N^2,\qquad v=1-w,
           \qquad k=(w\lambda-vt)^{1/2}.
$$
$0\le v$ 充分小时，$k$ 有严格正下界且 $T=\lambda+t$。这里 $v$ 是无量纲动量差，不作时空坐标。

## 结论

存在 $\mathscr H(M,N,\lambda)$，在 $(N,\lambda)$ 上为分布，测试后在 $M$ 上为局部有限复测度且绝对连续于物理剪切谱。对于所有实 $q$，有
$$
 \boxed{\quad
   (A_q R_\lambda)(N)\,d\rho(N)
     = R_\lambda(N)\,d\rho(N)
        -\frac{q^2}{2\pi}
             \int_M\frac{\mathscr H(M,N,\lambda)}{M^2+q^2}.
       \quad}                                                       \tag{1}
$$
这里 $A_q=J^*\mu(e^{iqy})J$，$R_\lambda(m)=(m^2+\lambda)^{-1}$。更具体地，$\mathscr H$ 是[前页 (3)](stieltjes.md#静止转动和上盖)的 $H$ 在 $w=1,\ k=\sqrt\lambda$ 上的广义函数值。固定 $\lambda$ 即可让 $q$ 变化；(1) 的严格意义仍为对 $\lambda,N$ 的分布测试。

令 $B(dy)=J^*\mu(dy)J$。式 (1) 给
$$
 \boxed{\begin{aligned}
     (J^*\Lambda^2 J R_\lambda)(N)\,d\rho(N)
          &=\frac1\pi\int_M\frac{\mathscr H(M,N,\lambda)}{M^2},\\
     (B(dy) R_\lambda)(N)\,d\rho(N)
          &=\frac{dy}{4\pi}\int_M M e^{-M|y|}
                                        \mathscr H(M,N,\lambda)
                                                 \qquad(y\ne0).
 \end{aligned}}                                                     \tag{2}
$$
第二行在半轴 $y>0$ 上延拓至 $\Re y>0$ 全纯，在 $y<0$ 上用反射。它没有将 $y=0$ 处的可能原子置零。两行中的剪切测度均为有符号读数。

## 沿角轨道移回

前页 $L$ 作用于 $H$ 为零。因为
$$
        Q^2=\frac{(\lambda+t+wr)^2}{4r}-t ,
$$
在正 $k$ 片上，它是 $(M,N,\lambda-vr)$ 的函数。这里与下文对振幅作变量替换时都指广义函数的拉回，不将变量替换的 Jacobian 乘进振幅。具体地先固定一段 $M$ 的正紧支撑。在 $k>0$ 的对应开片，$Lw=2wk$ 不为零，改用 $M,N,\xi=\lambda-vr,w$ 后，$L$ 就是 $2wk\partial_w$。故
$$
        H(M,N,1-v,(w\lambda-vt)^{1/2})
                    =\mathscr H(M,N,\lambda-vr).                   \tag{3}
$$
沿轨道的 $w$ 区间是连通的，因为 $k^2=w(\xi+t+(1-w)r)-t$ 为关于 $w$ 的凹二次式。式 (3) 因而定义局部横截取值，无需预设 $H$ 在全部参数中光滑，包括 $w=1$ 附近。此时 $w=1$ 是原始两行振幅的内部点，只有负转移推导的物理公式先限在 $w<1$。

## 横截面的质量上盖

取固定正紧的 $(N,\lambda)$ 盒并略扩，使所有 $0\le v\le v_0$ 上 $k$ 离零。对支在该盒的任意光滑测试 $\psi$，$D>0$，有
$$
 \boxed{\quad
   \left\|\mathbf1_{[D,2D]}(M)
       \big\langle\mathscr H(M,N,\lambda-vr),\psi(N,\lambda)
                                     \big\rangle_{N,\lambda}
        \right\|_{\rm TV}
           \le C_\psi
            \begin{cases}
              D^{5/2},&D\le1,\\
              D^{\beta+1/2},&D\ge1 .
            \end{cases}
       \quad}                                                       \tag{4}
$$
$\mathrm{TV}$ 为全变差，$C_\psi$ 只需有限阶半范数且与 $v$ 无关。

为证，把 $v$ 换为 $v'$，同时把 $\lambda$ 换为 $\lambda'=\lambda+(v'-v)r$。在 (3) 中不改变任何自变量。可用
$$
        d=\epsilon(1+D^2)^{-1}
$$
宽度的光滑概率窗在 $v'$ 积分，$\epsilon>0$ 固定足够小。这样 $\lambda'$ 留在所取略扩盒，且允许 $v'$ 略负。转回原来的 $k$ 时使用 $d\lambda'=2k\,dk/(1-v')$。窗的归一化付 $C/d$，其余因子在变元
$$
       (v'-v)/d,\qquad M/D,\qquad N,\qquad k
$$
中有一致的固定阶半范数界，定义 $H$ 的系数还给 $C D^2/(1+D)^4$。因此[前页 (4)](stieltjes.md#静止转动和上盖)的论证在 $L=1$ 给
$$
       C_\psi\, d^{-1}\sqrt D (1+D)^\beta
                                     \frac{D^2}{(1+D)^4}.
$$
详细地，窄的比值窗不能在 $b,b'$ 两个原坐标上按固定宽度的导数估计。改取
$$
        \theta=\frac{\log(b'/b)-\log(1-v)}{d}.
$$
$\theta$ 的支撑固定，$(v'-v)/d$ 是它的光滑函数，固定阶导数一致有界。先以 $\theta$ 和其余上述变量作张量展开。每份 Fourier 相位 $e^{i\zeta\theta}$ 可精确拆为 $b'$ 和 $b$ 上的两份模一乘子及常数相位，二次范数不付 $d$ 的额外负幂。在拆分前可按 $b,b'$ 的公共正紧支撑加窗，再把 $\theta$ 的紧窗作为实轴上的光滑紧支函数作 Fourier 积分，避免周期化引入其它比值段。$k=\kappa'-(1-v')\kappa$ 和 $\lambda'=(k^2+v't)/(1-v')$ 在该坐标中各阶一致光滑。每份张量仍可额外乘任意模至多一的 $M$ 窗，故与前页相同给全变差和绝对连续性。这证明 (4)。

## 极限与反演

对 $w<1$ 使用[前页 (9) 末式](stieltjes.md#消去横向接触)，在 $(N,\lambda)$ 坐标写成
$$
     \int_M \frac{\mathscr H(M,N,\lambda-vr)}{M^2+q^2}
          =\frac{2\pi}{q^2}
             \big[R_\lambda(N)-(A_q R_{\lambda+vq^2})(N)\big]
                                                        \,d\rho(N)
                            \qquad(q\ne0).                          \tag{5}
$$
高端按 (4) 除以 $D^2$ 后至多 $C D^{\beta-3/2}$，低端至多 $C D^{1/2}$，均二幂可和。每个固定质量带的左边关于 $v$ 在测试后连续，由 (3) 移动测试即可，也可固定上节那份缩放宽度来看。右边用磁预解式的二次连续性及 $A_q$ 收缩。因此原来按所有变量的分布式在每个 $v>0$ 成立，并可送 $v\downarrow0$。这就给 (1)。关键是**先保留预解式分母**，高质量端的 (4) 不允许直接对 $\int_M H$ 作同样取值。

再送 $q\to0$。由[热差估计 (3)](../light/formfactor.md#收敛与换元)及真实二阶矩，左端的二阶系数为 $-\tfrac12 J^*\Lambda^2 J R_\lambda$，右端可用相同的二幂和。这给 (2) 首行。对 (1) 的 $q$ 变量作逆 Fourier，使用 $e^{iqy}$ 的特征函数约定。在 $y\ne0$ 处
$$
       \mathcal F^{-1}_{q\to y}
          \left(-\frac{q^2}{M^2+q^2}\right)=\frac M2 e^{-M|y|}.
$$
可先在质量紧带作此式。频率侧全尾以 $q^2\int_M M^{-2}\,|d\mathscr H|$ 控制，此处已对 $\lambda,N$ 测试。位置侧在远离零点的紧段用指数尾，故给 (2) 次行。左边在一般联合测试下的定义也可先把 $\lambda,N$ 作光滑张量展开，每项用 $B$ 正、总质量为恒等的有界测度配对。

## 一个小频率余量

式 (4) 在低质量端还给按固定几何测试的
$$
     (A_q R_\lambda)(N)\,d\rho(N)
          =\big[R_\lambda(N)-\tfrac12 q^2
                         (J^*\Lambda^2 J R_\lambda)(N)\big]d\rho(N)
                                      +o(|q|^{5/2}) .               \tag{6}
$$
先以 (4) 将余量按带估为
$$
       C q^2\sum_{D\le1}D^{1/2}\min(1,q^2/D^2)+O(q^4)
                           = O(|q|^{5/2}).
$$
这里 $D$ 走二幂。改成小量只需将低端 (4) 的 $O(D^{5/2})$ 提为 $o(D^{5/2})$。事实上 $D\le1$ 时上节可以固定小宽，提出 $D^2$ 后系数在 $M/D$ 及全部固定变量中有一致光滑界。每个张量项固定第二槽及 $b,\kappa$ 的正紧、紧动量窗，第一槽的应力波除以 $\sqrt D$ 一致有界且支在 $M\in[D,2D]$。由点型 (3)，两槽均在共同有限能量带，磁点在该带有界。第一槽向量在全部模至多一的额外应力质量乘子下都弱趋零，因为固定测试向量在该带的投影范数趋零。用统一的可和张量系数上盖即可先取有限项再去尾。对 (6) 只需 $v=0$ 的此改进。式 (6) 是对正质量输出测试的弱估计，并未给全磁质量范数的同阶上盖。
