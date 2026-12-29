# 角振幅导数的统一严格下界

ising-02，Lacia。目标为[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。取[低动量比较 (1)–(7)](source.md)、[自旋一检验 (1)–(3)](spin.md)、[导数余项 (2)](score.md)、[质量的有限传播](../loss/threshold.md#热核给内部测试)及其候选上游。允许[回归平衡测度](../balance/return.md)总量无穷。这里保留[原始压力式在有限中心窗上的解释](density.md#带号转动式的中心窗)。只使用不变概率时可直接采用 07 [压力式 (2)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md)及其上游。未假定 $Cd=0$ 或 $Cv_1$ 有 Hilbert 向量代表。

## 结论

写 $d=-u_\ell(1)/2$，$N=N_1$，$J=\|\mathsf M N\|^2$，$H=1+\mathsf M^2$。取[全轨道导数](../infinite/speed.md)中的 $Q_*=Q(1,1)$，不变概率情形为 $4F(1,0,-1)$。取
$$
     U_p=\mathscr R(p)N_p,\qquad
           W=\mathscr R(1)\partial_p U_p|_{p=1}
                       -2\mathsf M^2 H^{-1} N .
$$
存在绝对常数 $c_*>0$，使
$$
    \boxed{\qquad
      6Q_*-J-4\|\mathsf M H^{-1/2}N\|^2
          =\|H^{1/2}W\|^2\ \ge\ c_*\|d\|^2 .
           \qquad}                                                 \tag{1}
$$
常数不依赖剪切谱系数、角重数或总中心质量。左端为[余项式 (2)](score.md#结论)和[导数图式 (1)](../infinite/speed.md#公式)相合。本页未给出对应的小量上界，故不据此消去 $B>0$。

## 反设与近似常方向

若 (1) 不成立，取一列候选数据，按 $\|d\|=1$ 重标后有 $\|W\|_{\mathcal V}\to0$，$\mathcal V$ 取 $H$ 的图范数。下文省略模型序号 $n$。按[低动量稿 (6)–(7)](source.md#所需的二阶矩一致紧性)，$\liminf B\ge\pi^2/8$。总有 $B\le\pi^2/4$。用
$$
    \theta=2\arctan m,\quad \theta_p=2\arctan(m/p),
    \quad h=(1+m^2)^{-1},\quad R_p=e^{-i\theta_p S}\mathfrak r,
          \qquad p>0 .
$$
记 $a_j$、$u$、$v$ 为[自旋检验稿](spin.md)中的归一角振幅及其平均读数。由该稿 (1)–(2)，有
$$
      \|u-v\|_{L^2(d\theta/\pi)}\to0,\quad
           \liminf a_1\ge 2(16\log2-11)>0,
        \quad a_j=\|\mathbf1_{\{|S|=j\}}v\|^2 .                    \tag{2}
$$
另一边，置 $b=\sqrt{4B/\pi}$，$F_p=p^{-2}(\mathsf M^2+p^2)U_p$，则
$$
        F_p(m)=b u(\theta_p),\qquad
        N_{-1}(m)= b h e^{i\theta S}u(\theta).
$$
这由伸缩与横反射得出。对每个**固定** $p>0$，在第一式的质量图对偶和第二式的质量图中，$u$ 均可替换为 $v$，误差随 $n\to\infty$ 趋零。第一式换元后权 $p/(1+p^2m^2)$ 受 $\max(p,p^{-1})h$ 控制。因此
$$
     \sup_{0<p\le1}\limsup_n\|F_p\|_{\mathcal V^*}<\infty .
                                                                    \tag{3}
$$
此处取上确界与上极限的次序不能交换使用。

## 先截断长度和传播时间

取 $g(m)=\cos\theta=2/(1+m^2)-1$，$X=g(\mathsf M)N_{-1}$。先证
$$
       \lim_{p\downarrow0}\limsup_n
          |\langle X,(I-\mathfrak r R_p)F_p\rangle|=0 .             \tag{4}
$$
取实径向窗 $\chi_L$ 在 $[0,L]$ 为一、支在 $[0,2L]$，一阶导数模至多 $C/L$。取
$$
       g_T(m)=2\int_0^T e^{-t}\cos(tm)dt-1,\qquad
        X_{L,T}=g_T(\mathsf M)\chi_L N_{-1} .
$$
则
$$
    \|X-X_{L,T}\|_{\mathcal V}\lesssim e^{-T}+L^{-1/2},\quad
      \operatorname{supp}_\lambda X_{L,T}\subset[0,2L+T],\quad
            \|D_\lambda X_{L,T}\|_2\le C_{L,T}.                    \tag{5}
$$
第一项用 $\sup|g-g_T|\le2e^{-T}$。长度尾由[乘子循环压缩 (2)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md#压缩型)可核对，$N_{-1}(\lambda)$ 的底范数及长度导数在 $\lambda>1$ 至多 $C/\lambda$，角梯度均方根至多 $C$，常数统一。支撑由 $\cos(t\mathsf M)$ 在长度方向的有限传播。最后 $\chi_L N_{-1}$ 在几何伸缩生成元域，范数受 $C_L$ 控制，在零端用 $N_{-1}=O(\lambda)$ 且长度导数 $O(1)$。$g_T$ 与伸缩生成元的交换由 $m g_T'(m)$ 控制，后者有界，直接在积分中对 $t$ 分部即可。限制到正长度上，伸缩生成元与 $D_\lambda$ 只差常数项和方向。这给 (5)。

由[低动量比较 (1)、(7)](source.md)，对固定 $L,T$，(4) 在 $X_{L,T}$ 上成立。用 (3)、(5) 及 $\mathfrak r R_p$ 与质量对易，最后送 $L,T\to\infty$ 即得 (4)。未在没有真长度支撑控制的测试上直接令 $p$ 趋零。

## 单独读取自旋一

固定 $p$，按 (2) 及 (3) 前的替换，在 (4) 的实部取 $u=v$。因为 $\mathfrak r R_p=e^{i\theta_p S}$，所有矩阵元只含 $a_j$。除以 $b^2\pi/2$ 得
$$
   \lim_{p\downarrow0}\limsup_n
       \left|\sum_{j\ge0}a_j I_j(p)\right|=0,
  \qquad
   I_j(p)=\int_0^\pi \cos\theta\,
             [\cos(j\theta)-\cos(j(\theta-\theta_p))]
                                           \frac{d\theta}{\pi}.     \tag{6}
$$
这里 $m=\tan(\theta/2)$。对每个固定整数 $j$，$\theta_p\to\pi$，故 $I_j(p)\to\mathbf1_{j=1}$。实际上
$$
              \sup_{j\ge0}|I_j(p)-\mathbf1_{j=1}|
                                   \longrightarrow0 .
$$
验证时先丢去 $0<\theta<\delta$，误差至多 $2\delta/\pi$。在 $[\delta,\pi]$ 上，$\pi-\theta_p=2\arctan(p\cot(\theta/2))$ 在 $C^2$ 范数中为 $O_\delta(p)$。故 $\theta-\theta_p$ 导数一致离零，二阶导数有界。一次分部给第二个余弦积分 $O_\delta(1/j)$，第一个积分也如此。先使 $\delta$ 小，再统一去掉大的 $j$，有限余项逐个取极限即可。这里未预设 $v$ 的自旋尾关于模型族一致紧。

因为 $\sum_j a_j=\|v\|^2\le1$，(6) 推出 $a_1\to0$。这和 (2) 矛盾，完成 (1) 的条件证明。
