# 真实梯度把内段缺陷按重心分给两端

**ising-c4-05 子研究，Lacia 的条件证明。** 接[正高度窄条 (1)–(7)](strip.md)及其输入，另用 03 的[点标记 (5)–(6)](../../20261211-ising-c4-03-even-channel/mark.md)、[标记二次界 (1)–(3)](../../20261211-ising-c4-03-even-channel/curve.md)、07 的[半空间一致性 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)及本端[局部能量](../energy/normal.md)。记号沿用窄条稿，特别 $t=c/N$，$\mathcal L$ 中的配对变量是 $r,\ell$，$y$ 是左端，$z$ 是右端。对光滑权 $w=w(r,\ell)$，记 $\mathcal L[w]$ 为把该稿 (1) 的内段测试再乘 $w$。

## 结论

取 $w_-=1-\ell/r$，$w_+=\ell/r$，则
$$
 \boxed{\qquad
   -2N\!\int_{x\in O_\pm} D q_t(f_N)\,D P_tG_N\,d\mu
                   \ \longrightarrow\ e^{-2c}\mathcal L[w_\pm].
      \qquad}                                                       \tag{1}
$$
若 $\Lambda_a$ 在内段非零，两端可同时选出非零极限。因 t13t 的[解析密度](../../20261211-conformal-locality/light/single.md)及 $C(v)>0$，在一处非零点附近可把窗口均取为非负。两端独立得到[窄条稿 (3)](strip.md)的下盖。

此处还有更局部的结论。记
$$
   u_y=E[X(y,t)\mid\xi],\quad B_y=D u_y,\quad
   \phi_y=\int H_N(y,z)u_z\,d^2z,\quad
   U_-=\int \phi_y B_y\,d^2y ,
$$
$U_+$ 交换积分次序并把梯度移到 $z$。则对每个足够小的 $\epsilon>0$，
$$
 \boxed{\qquad
   \|{\bf1}_{O_-}D P_t G_N-U_-\|_{\mathscr E}
       +\|{\bf1}_{O_+}D P_t G_N-U_+\|_{\mathscr E}
          \le C_{\epsilon,c}
              \big[t^{5/2-\beta}+t^{3-2\beta-\epsilon}\big].
       \qquad}                                                      \tag{2}
$$
两幂均严格大于 $3/2$。故 (1) 也可去掉区域限制、将第二个梯度替为对应的 $U_\pm$。未要求 $U_\pm$ 自身是梯度。

## 分离两点的条件协方差

在距两个端片至少固定余量的两枚半盒侧顶面先作预测，给定真面后两盒内部独立。对 $s,v\in[t/2,2t]$ 记
$$
 \Gamma_{s,v}(y,z)
       =\Gamma_\xi(X(y,s),X(z,v)),\qquad
 u_y(s)=E[X(y,s)\mid\xi].
$$
由分离组相对上盖和前稿 (4) 的两份振幅，及点标记稿 (6) 的逐面上盖，
$$
 \|\Gamma_{s,v}\|_2\le C t^3g(t)^2,\qquad
 \|\Gamma_{s,v}\|_\infty\le C t^{2+2\kappa}g(t)^2 .                  \tag{3}
$$
各固定 $j\ge0$ 的 $s,v$ 偏导在上确界范数中至多 $C_j t^{-j}g(t)^2$。确实在每个磁点周围取宽度为 $t$ 小固定倍的清洁球壳，[点插入稿 (2) 末段](../../20261211-conformal-locality/local/point.md)给对球外任意资料的这样的上盖，另一点也替换成壳预测。只用有正间隔的小开区，固定壳代表可对参数微分。因而对任意 $0<\delta<1$，
$$
       \|(\partial_s,\partial_v)\Gamma_{t,t}\|_2
                                  \le C_\delta t^{2-\delta}g(t)^2 . \tag{4}
$$
取步长 $t^{1+\delta}$ 的 $j$ 阶精度差分即可。主项用 (3) 首式除以步长，误差至多 $C_j t^{-1+j\delta}g(t)^2$，选 $j\delta\ge3$。所有估计在两端紧片上一致。

记 $u_{yz}=E[X(y,t)X(z,t)\mid\xi]$、$\Gamma=\Gamma_{t,t}$，$I=\int B_y B_z M(dx)$。有精确式
$$
       \|D\Gamma\|_{\mathscr E}^2
            =-E[\Gamma\,\partial_t\Gamma]+2 E[\Gamma I],
              \qquad
       0\le E I=-\partial_\tau K\big(\sqrt{r^2+\tau^2}\big)
                                            \big|_{\tau=2t}\le C t, \tag{5}
$$
$\partial_t$ 在首式同时移动两点。为证，正高度预测 $u_{yz},u_y,u_z$ 的 $A$ 作用为负的共同高度导数，由半群和点壳微分。它们有界且在型域，故乘积和 $\Gamma$ 同样如此。对 $u_y,u_z$ 分别以 $\Gamma u_z,\Gamma u_y$ 测试，梯度乘法律给 (5) 首式；不需假定 $I$ 属于二次空间。后式由 $B_y,B_z\ge0$ 及镜像两点得出。由 (3)–(5)，
$$
       \|D\Gamma\|_{\mathscr E}^2
            \le C_\delta t^{5-\delta-4\beta}
                    +C t^{3+2\kappa-2\beta}
            \le C t^{3-2\beta}
$$
其中取 $\delta<2-2\beta$。在两端积分，$\iint |H_N|\le C_c t$，得
$$
       \|D P_tG_N-U_- -U_+\|_{\mathscr E}\le C_c t^{5/2-\beta}.
                                                                    \tag{6}
$$
这里正高度各项可以先在固定 $N$ 取有限张量逼近。总能量随位置的连续性也可直接用正高度反射配对的分离核，乘积型域的连续性再用点壳的一致上确界导数。

## 单端的远处代价

固定 $y$ 在左窗。令 $\nu_y=\int_{O_-^c}|B_y|^2 M(dx)$。则
$$
        E\nu_y\le C t^3 g(t)^2,\qquad
        \|\nu_y\|_2\le C t^{2+2\kappa}g(t)^2 .                       \tag{7}
$$
为核对无穷端，把 $O_-^c$ 放入以 $y$ 为心、半径 $R$ 从一固定正数起至无穷的二幂环带。按[相对梯度 (3)](../energy/rank.md)在 $R$ 单位下计算，每个环的随机能量多乘 $R^{-1} g(t)^2$，因为换元后取的磁点已用自身高度 $t/R$ 的磁单位归一。在单位环上，按[贴壁两点比较](../wall.md)或 t16x [偏移稿 (2)](../../20261211-ising-kac-fold/generator/offset.md)的两盒证明，近面归一磁点的相对梯度由其升到固定高度的振幅乘常数上盖。其逐面上盖为 $C(t/R)^{1+\kappa}$，故相应随机能量由 $C(t/R)^{2+2\kappa}$ 乘单位环参考标记质量上盖。后者二次范数一致有界，见 03 标记二次界。均值另用两盒分开后的二次标定，即在梯度点放尺度 $l$ 的正磁窗，条件协方差平方均值至多 $C l^3(t/R)^3$，乘 $d_2(l)$ 再取极限。于是两条上盖分别乘回 $R^{-1}g(t)^2$ 并求和即得 (7)。

另一方面每个固定有限 $p$ 都有
$$
                  \sup_y\|\phi_y\|_{p}\le C_{p,c} t^{3/2-\beta}.
$$
这是前稿 (5) 的一端条带积分，先条件期望收缩，实虚部用 Wick 上盖，积分时用 $|H_N|$ 和二点的条带平方积分。取 $p$ 充分大，用 Hölder、(7) 两矩插值，得
$$
   \|{\bf1}_{O_-^c}\phi_y B_y\|_{\mathscr E}
             \le\|\phi_y\|_p\|\nu_y\|_{p/(p-2)}^{1/2}
             \le C_{\epsilon,c}t^{3-2\beta-\epsilon}.
$$
对 $y$ 作 Minkowski，对右端同样处理，再用 (6)，得 (2)。

## 两端差只需刚体转动

窄条稿已给 (1) 的两端和。为分开两端，按 (2) 用 $U_- -U_+$ 检测，误差乘 $N\|Dq_t(f_N)\|$ 后仍趋零。$q=q_t(f_N)$ 可以在型范数中先做实虚部分别的有界截断 $q^L$，对两份乘积 $\mathcal E(q^Lu_z,u_y)$ 及 $\mathcal E(q^Lu_y,u_z)$ 作差，含 $q^L B_y B_z$ 的项正好消去。取截断极限得
$$
     \int Dq\,(u_z B_y-u_y B_z)\,d\mu
              =E[q\,(u_z A u_y-u_y A u_z)] .
$$
因 $A u_y=-\partial_su_y(s)|_{s=t}$，(4) 给右侧替换成
$$
       -(\partial_s-\partial_v)
            E[q\,E[X(y,s)X(z,v)\mid\xi]]\big|_{s=v=t}
$$
的误差至多 $C_\delta\|q\|_2\,t^{2-\delta-2\beta}$，取 $\delta<2-2\beta$。这里 $\|q\|_2$ 一致有界。由质量谱，$|p|\ge N/2$ 的谱积分对 $|\widehat f_N|^2$ 有常数上盖，因 $A\ge|p|$，$\int e^{-2tm}d\rho_0\le C/t$。其余用 $\widehat\chi(p-Ne_2)$ 的迅降及低频至多 $C(1+|\log(t|p|)|)$ 的谱积分上盖即可。因此误差乘 $N\iint |H_N|$ 后仍消失。

用半空间一致性，把该配对写成
$$
      \int f_N(x)\,Q((x,t);(y,-s),(z,-v))\,d^2x .
$$
设 $s=t+d,v=t-d$，$h=2t$，采用前稿的 $x=y+\ell e+uJe$。在 $d=0$，两点距离的一阶变化为零，$x$ 点沿新连线的投影坐标的一阶变化为 $2h/r$，距新连线的距离的一阶变化为
$h(1-2\ell/r)/\sqrt{u^2+h^2}$。这由新连线向量 $(r e,2d)$ 及左端到插入点向量 $(x-y,h+d)$ 直接得到。故导数等于
$$
       (1-2\ell/r)\partial_h q_{\sqrt{u^2+h^2}}(-\ell,r-\ell)
              +(2h/r)\partial_\ell q_{\sqrt{u^2+h^2}}(-\ell,r-\ell).
$$
第一项按前稿取极限，给 $\mathcal L[1-2\ell/r]$ 乘 $e^{-2c}$。第二项在小横距区对 $\ell$ 分部，光滑窗乘相位的任意固定有限阶 $r,\ell$ 导数有界，仍因为 $s'=Nr(e\cdot e_2)$ 在固定紧集。06 稿的径向导数展开积分后给 $O(1+|\log\sqrt{u^2+h^2}|)$ 的分布上盖，在 $u$ 中一致可积，故整个第二项由前因子 $h$ 消去。离开小横距区时核及相应导数光滑有界，同一结论成立。于是两端差的极限为 $e^{-2c}\mathcal L[1-2\ell/r]$，结合两端和得 (1)。

**范围。** (1) 是对每个固定 $c>0$ 的真实混合能量分解。与一阶仿射位置的消去相容，未从两端系数为正推断混合能量逐点同号，也未得到缺陷为零。
