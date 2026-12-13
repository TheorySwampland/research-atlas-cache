# 两频率与迹槽的联合带宽

Lacia。沿用[复热时 (1)](heat.md)、[复频率 (1)–(4)](sector.md)、03 [联合 Gram (1)][border]、02 [迹表 (1)][table]及相应候选前提。取单条实际切线，$p,q$ 为正实参数时，按 03 的规范置
$$
    g_X=pqG_X(p,q),\qquad h_X=pqH_X(p,q),\qquad
    k_X^{\varepsilon,\varepsilon'}=4pqK_X(\varepsilon p,\varepsilon' q),
                       \quad\varepsilon,\varepsilon'\in\{-1,1\}.
$$
下文固定符号。$p=e^u,q=e^v$。共同带宽的增量可以很小。

## 结论

存在 $\omega>0$，使三个核均在
$$
         |\Im u|,|\Im v|<\pi/4+\omega                               \tag{1}
$$
联合全纯，且对全实部、全切线一致有界。与原有域在交集上相同。还有共同 $c>0$，
$$
  |k_X^{\varepsilon,\varepsilon'}|+|h_X|
              \le C e^{-c|\Re u-\Re v|}
                                                                    \tag{2}
$$
在把 $\omega$ 减半后的域成立。特别对任何固定中心 $w\in\mathbb R$，$u=w+t/2,\ v=w-t/2$，$k_X$ 和 $h_X$ 关于 $t$ 的 Fourier 变换满足
$$
      |\partial_\xi^n\widehat k_X(\xi)|
              +|\partial_\xi^n\widehat h_X(\xi)|
                     \le C_n e^{-(\pi/2+\omega/2)|\xi|}.              \tag{3}
$$
这里帽的两个自变量已按上文代入。不取任一切线的伸缩不变性。$g_X$ 在 (1) 取到的是有界性，故也有乘高斯后的 (3)，未由此断言逐条 $g_X$ 远端可积。

## 先给真波再取极限

写 $V_{j,z},E_R$ 如复热时稿，$L_p=J_\ell[M^2/(M^2+p^2)]$，$Z_{\varepsilon p}$ 如[定值稿](contact.md)。取 $0<2\omega<\delta$，在 $|\arg p|\le\pi/4+\omega$ 上，
$$
     |p|\left(\|E_R Z_{\varepsilon p}\|+\|E_R L_p\|\right)
                                  \le C R^{-3/2}.                   \tag{4}
$$
确实，取 $|\alpha|\le\delta$，使 $\Re(p^2 e^{i\alpha})\ge c|p|^2$。有普通范数积分
$$
 \begin{aligned}
   E_R Z_{\varepsilon p}
       &=\int_0^{e^{i\alpha}\infty}
             e^{-p^2 z} E_R(V_{t,z}+\varepsilon p V_{w,z})\,dz,\\
   E_R L_p
       &=\int_0^{e^{i\alpha}\infty}e^{-p^2 z} E_R V_{\ell,z}\,dz .
 \end{aligned}                                                       \tag{5}
$$
用 (1) 的热时估计，积分费用至多
$C R^{-3/2}\int_0^\infty e^{-c|p|^2 t}(t^{-1/2}+|p|)dt$，给 (4)。证明 (5) 时先取正实 $p$ 和正射线。将热时下限截在 $\epsilon$，则积分只是质量波乘 $e^{-\epsilon(M^2+p^2)}$。普通平方可积部分直接收敛。对 $J_j1$ 的奇异项，$j=t,\ell$，用 02 [正长度 (1)–(3)][zero]。在 $\Lambda>l$ 上 $J_j e^{-\epsilon M^2}$ 的极限分别为 $Z,-2Z$。具体可将该热核的余弦原像截到 $[0,l/2]$，补一个同支撑的光滑窗使积分不变。切掉的尾和补项在质量侧的任一固定 Schwartz 半范数上指数小，余项由该稿 (1) 精确给出。故 (5) 的普通范数极限在每个正长度段均正确。$\Lambda=0$ 上 $E_R=0$，无需读一个裸点波。改变积分射线时零端小弧由 $|z|^{-1/2}$ 控制，大弧由两射线之间的共同指数控制，分相交小域作全纯延拓即可。

取固定非负非零光滑环窗 $\chi$，支在 $1<|x|<2$。将 $pL_p,p Z_{\pm p}$ 乘上 $\mu(\chi(x/R))^{1/2}$，再除以
$$
            \left(4\int\chi(x/R)\tau_X(x)\,dx\right)^{1/2}
                                    \asymp R^{-3/2}
$$
得到三份一致有界的全纯向量，$\tau_X$ 取 03 [密度 (1)][density]的归一。取 Gram，左槽用 $\bar p$。在正实轴由 03 联合 Gram 的证明，极限按块为 $2g_X,h_X,k_X/4$。由 (4) 正规族及实轴唯一性，整个 (1) 上联合全纯收敛，仍然一致有界。这里只说每个切线的极限，并不要求 02 迹表的误差有统一幂。

## 实部无界

$k_X$ 在实轴的指数界用复频率 (3)。对 $h_X=(p/q)c_X(\nu(-q)L_p)$，逐片用
$$
    \|\mathbf1_{l<\Lambda\le2l} L_p\|\le C l^{-1/2}e^{-cpl},\qquad
           |\nu(-q)|\le C\min(1,q^2l^2),\quad\|c_X L_l^{\rm proj}\|\le C\sqrt l ,
$$
其中 $L_l^{\rm proj}$ 表长度投影。二幂求和在 $q\le p$ 至多 $Cq/p$，$q>p$ 至多 $C(p/q)(1+\log(q/p))$。固定实中心 $w$，将 $t$ 延拓，乘 $e^{(t-t_0)^2}$ 在任意实 $t_0$ 上下作三线，得 (2) 于 $\Im(u+v)=0$。对一般复参数，沿
$(u(z),v(z))=(\Re u,\Re v)+z(\Im u,\Im v)$ 直接用同一方法，取下边实轴，上边 $\Im z=1+c_\omega$，所给点取 $z=i$，实部的移动量用高斯支付。由 (2) 移线即得 (3)。

[border]: ../../20261211-ising-c4-03-even-channel/ray/border.md
[table]: ../../20261211-ising-c4-02-entropy/beam/table.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[density]: ../../20261211-ising-c4-03-even-channel/ray/density.md
