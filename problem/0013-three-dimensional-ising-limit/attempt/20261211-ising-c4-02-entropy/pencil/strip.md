# 换轴波在右半平面的图值全纯延拓

ising-02，Lacia。采用[解析上盖 (1)–(8)](upper.md)及其候选输入。本页不需要多乘子压力式，允许回归测度总质量无穷。不要求角算子与联络强对易。以下延拓的是实轴上换轴后的**整个向量** $U_p=\mathscr R(p)N_p$，未将 $\mathscr R(p)$ 单独延拓成有界算子。

## 结论

质量图 $\mathcal V=\operatorname{Dom}\mathsf M$，取 $H_1=1+\mathsf M^2$ 给出的范数。存在 $\Re p>0$ 上的 $\mathcal V$ 值全纯延拓，且有绝对常数的上盖
$$
      \boxed{\quad
      \|U_p\|_{\mathcal V}\lesssim
         (\Re p)^{-9/2}\|d\| ,
                   \qquad 1/2\le |p|\le 2 .
         \quad}                                                     \tag{1}
$$
$\Re p<0$ 用反射和负号换元即可。在正质量表示里取
$$
           g_j(x)=e^{(j+1/2)x}U_1(e^x),\qquad j=0,1 .
$$
括号内 $e^x$ 表质量变量。相应的 Mellin 估计为
$$
       \int_{L\le|\xi|\le2L}
             e^{\pi|\xi|}\sum_{j=0,1}\|\widehat g_j(\xi)\|^2d\xi
               \lesssim L^9\|d\|^2,\qquad L\ge1 .                   \tag{2}
$$
特别 $e^{\pi|\xi|}(1+|\xi|)^{-9-\epsilon}$ 作为全轴权时，积分受 $C_\epsilon\|d\|^2$ 控制。

## 扣除波的常微分式

沿用[解析上盖稿](upper.md#扣除波的两个方程)的记号，先令 $\|d\|=1$。写 $H_p=\mathsf M^2+p^2$，这里改用 $p$ 作自变量，
$$
      w_p=V_p w,\qquad u_p=V_p u=c/\lambda-w_p,\qquad
      K_p=p\phi(p\lambda)(k+(1+2p\lambda)l).
$$
正实轴上 $D=\lambda\partial_\lambda$ 在 $w_p$ 上正是 $p\partial_p-1$。将[上盖稿 (4)](upper.md#扣除波的两个方程)后两式相减，消去 $\lambda^2 u_p$。于是
$$
   H_p D(D-1)w_p+2p^2(1+2D)w_p=-p^2 K_p,
       \qquad
   \boxed{\quad \partial_p^2(H_p w_p/p)=-K_p/p .\quad}             \tag{3}
$$
第二式将前式除以 $p^3$ 后展开。它在 $\mathcal V_2^*$ 中成立，$\mathcal V_2=\operatorname{Dom}\mathsf M^2$ 取 $\|H_1 f\|$ 范数。

按[源项估计 (5)](upper.md#指数源项与零端)，$K_p$ 在整个右半平面为 $\mathcal V^*$ 值全纯函数。对 $1/4\le |p|\le3$，记 $\delta=\min(1,\Re p)$，有
$$
                 \|K_p\|_{\mathcal V^*}\lesssim\delta^{-7/2}.
$$
确实长度环 $R$ 上标量系数及一阶对数导数受 $C(1+R)^2e^{-\delta R/2}$ 控制，乘 $R^{3/2}(1+R^{-1})$ 按二幂带求和即得。在任意右半平面紧片也有相应上盖。

令 $a=H_1 w_1$，$b=\partial_p(H_p w_p/p)|_{p=1}$，由[上盖稿 (3)](upper.md#扣除波的两个方程)它们在 $\mathcal V_2^*$ 中有绝对范数上盖。因此
$$
         w_p=p H_p^{-1}
             \left(a+(p-1)b-\int_1^p(p-r)K_r\frac{dr}r\right)
                                                                    \tag{4}
$$
给出了底空间值全纯延拓。取 $1/2\le |p|\le2$，从一到 $p$ 的直线段离零有统一正距。谱定理给
$$
    \|H_p^{-1}\|_{\mathcal V_2^*\to L^2}
       =\|H_p^{-1}\|_{\mathcal V^*\to\mathcal V}
       \le C/\delta ,
$$
因为 $\Re[e^{-i\arg p}(m^2+p^2)]=\cos(\arg p)(m^2+|p|^2)$。式 (4) 的积分至多 $C\delta^{-3/2}$，由 $\int_0^1 t(\delta+t)^{-7/2}dt$ 控制。故
$$
         \|w_p\|_2\lesssim\delta^{-5/2},\qquad
         \|\partial_p w_p\|_2\lesssim\delta^{-7/2} .                \tag{5}
$$
后一项用半径为小常数乘 $\delta$ 的 Cauchy 估计，前一项在稍大的模长环带同样成立。

## 旋转配对的局部能量

记 $M=\mathsf M$。若 $v$ 在正长度开带局部属于质量型，$f$ 为支在该带的非负实光滑径向窗，则
$$
   \begin{aligned}
      \Re\langle f^2v,M^2v\rangle
            &=\|M(fv)\|^2-\|f'v\|^2,\\
      |\Im\langle f^2v,M^2v\rangle|
            &\le2\|M(fv)\|\,\|f'v\| .
   \end{aligned}                                                     \tag{6}
$$
第一式由径向双对易子。第二式可先在 $v$ 两端乘更大的光滑窗，使其在全轴图中。对非负 $f$ 和 $\epsilon>0$，取 $g=\log(f+\epsilon)$。由径向双对易子，$e^{it g}$ 共轭质量二次型在 $t$ 上是非负二次多项式，故
$$
        |\langle z,i[g,M^2]z\rangle|
                                \le2\|Mz\|\,\|g'z\|.
$$
把 $z=(f+\epsilon)v$ 代入。因 $f+\epsilon=e^g$，由二重对易子链式法则
$e^g M^2 e^{-g}=M^2+[g,M^2]-(g')^2$，按型解释。这给出虚部估计，令 $\epsilon\downarrow0$ 即得非负窗所需结论。

具体用于
$$
         H_p v=\lambda^{-2}K_0+v_0
$$
在正长度开轴成立，$K_0\in\mathcal V^*$，$\lambda^2 v_0\in L^2$，$\lambda^2 v\in\mathcal V$，$\lambda v\in L^2$，零长度上补零。取 $f=\lambda^2\chi$ 的双端非负对数截断，令 $\chi\to1$。有 $\chi\lambda^2 v,\chi^2\lambda^2v\to\lambda^2 v$ 于图域。为说明这一点，记 $z=\lambda^2 v$，则 $\|\chi' z\|\to0$ 由 $z/\lambda\in L^2$。径向窗的图估计给 $\chi z,\chi^2 z$ 图范数有界，因底空间强收敛而图弱收敛。再在 (6) 第一式以 $\chi,z$ 代 $f,v$，即得图范数也收敛。将与 $f^2v$ 的原配对乘 $e^{-i\arg p}$ 再取实部。记 $A_v=\|\lambda^2 v\|_{\mathcal V}$，在 $1/2\le|p|\le2$ 有
$$
    \delta A_v^2\lesssim
       A_v(\|K_0\|_{\mathcal V^*}+\|\lambda^2 v_0\|_2)
           +\delta^{-1}\|\lambda v\|_2^2.                           \tag{7}
$$
这里用 (6) 控制虚部后以 $\delta$ 的小常数倍吸收含 $\|M(fv)\|^2$ 的项。对右半平面任一紧片可将 $\delta$ 换成片依赖的正常数。

## 在整个右半平面延拓

先在正实轴附近取[上盖稿 (7)–(8)](upper.md#质量图的递推)给出的 $\lambda^2 u_p$ 图值全纯芽，其中 $u_p=c/\lambda-w_p$。这个表达式可在每个紧长度带上用 (4) 全纯读取。记 $\mathcal O$ 为从 $p=1$ 的芽作图值延拓所得的右半平面内最大连通开域。因为在长度紧带上已有唯一的底空间值，且在零长度上恒取零，故无多值问题。局部方程 $H_p u_p=\lambda^{-2}K_p$ 延拓到整个 $\mathcal O$。确实在正长度紧带上除以 $\lambda^2$ 保持图解析性，可对光滑长度局部化的任意图测试用全纯唯一性。

说明 $\mathcal O$ 相对闭。取任一右半平面紧片，令 $p_0$ 属于它和 $\mathcal O$ 的交。下标 $n$ 记以 $p-p_0$ 展开的系数。对 $v=(u_p)_n$ 用 (7)，此时
$$
        K_0=(K_p)_n,\qquad
            v_0=-2p_0(u_p)_{n-1}-(u_p)_{n-2},
$$
负下标为零。$K_0$ 的图对偶范数和 $(w_p)_n$ 的底范数均受 $C^{n+1}$ 控制，常数只依赖所取紧片，因两者已在全右半平面解析。对 $n\ge1$ 有 $v=-(w_p)_n$，因此 $\|\lambda v\|^2\le A_v C^{n+1}$。对 $n=0$，在 $\lambda<1$ 直接用 $c/\lambda-w_p$，在 $\lambda>1$ 用底空间 Cauchy，得到 $\|\lambda v\|^2\le C+C A_v$。故由 (7) 的两阶递推 $\|\lambda^2(u_p)_n\|_{\mathcal V}\le C_1^{n+1}$，其中 $C_1$ 与片内中心点无关。这个统一收敛半径使每个相对边界点也有延拓。于是 $\mathcal O$ 为整个右半平面。

现在对每个 $p$ 在所求模长环上用 (7) 取 $v=u_p$，$v_0=0$。与上面 $n=0$ 相同的分段给
$$
       \|\lambda u_p\|^2\lesssim
          (1+\|w_p\|)^2+(1+\|w_p\|)A_{u_p}.
$$
按 (5) 及 $K_p$ 的图对偶上盖，得到 $A_{u_p}\lesssim\delta^{-9/2}$。最后用
$$
     U_p=\tfrac12 p^2\lambda^2 u_p
       -p^2 H_p^{-1}(2p\partial_p w_p-w_p+K_p/2) ,
$$
即[上盖稿 (4)](upper.md#扣除波的两个方程)的实轴公式，得到整个图值延拓与 (1)。

## Mellin 估计

对实 $s$，质量对数坐标下的 $U_{e^s}$ 给 $e^{(j+1/2)s}g_j(x-s)$。取 Fourier 变换，先投到任意有界 $\xi$ 段，用 (1) 全纯延拓到 $s=it$、$|t|<\pi/2$。倍率因子为 $e^{it(j+1/2)+t\xi}$。送频率截断到无穷得
$$
       \int e^{2t\xi}\sum_{j=0,1}\|\widehat g_j(\xi)\|^2d\xi
                              \lesssim(\cos t)^{-9}\|d\|^2 .
$$
取 $t=\pm(\pi/2-1/L)$ 即得 (2)。尚未证实边界上的九次损失是最优值。
