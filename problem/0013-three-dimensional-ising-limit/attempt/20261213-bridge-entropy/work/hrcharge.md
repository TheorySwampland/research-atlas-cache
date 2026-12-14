# 真热法向的跨尺度总和式

## 1　将临界参数图接到真实周期相界

采用[全表 (1)–(5)](grbase.md)、[真热法向](grnormal.md)、[两团热秩一第 2 节](criticalchannel.md)、[零场标记 Ward (5)](dridentify.md)按全表稿给出的参数范围及各自的候选前提。下文为纸面候选。取 $X=X_v$，$2\le K<(3+\lambda)/2$，记
$$
        B=\operatorname{diag}(3-k_i),\quad \Theta=P_{Bv},\quad
        P_u=\sum_i u_iP_i,\qquad k(r)=\sqrt{K_X(r)} .
$$
热单位按全表稿，$\Lambda_X(E)=1$，$P_1=a_X E$，$\ell_v(u)=\Lambda_X(P_u)$。**定理。** 对任意消热方向 $\ell_v(u)=0$，
$$
    \boxed{\quad \int_{\mathbb R^3}
       \Lambda_X\big(\Theta(x) P_u(0)\big)\,dx=-\ell_v(Bu) .\quad}    \tag{1}
$$
只读分离核，积分绝对收敛。特别地，[微观周期相界角律 (1)–(2)](flux.md)的纵向极限现在有确定的高频端。使用同一热单位，
$$
          \lim_{s\to\infty}4 F_X(s e_3)=\ell_v(B^2v) .             \tag{2}
$$
先按该稿取原格长波极限，后增大连续频率。若只激活两个能量 $\lambda,h$ 且 $h>\lambda$，右边恰为 $(h-\lambda)(3-\lambda)a_X v_1$，因为 $\ell_v(Bv)=0$。故只要混入真实热层，极限可分辨其符号。若仅一个能量，则两迹热荷若不恒零，必有正负两部分均非平凡。这里区别于真空迹二点的正性。

## 2　只在远端有消热增益的一侧保留积分

以 $r=|x|$。计算热荷时可先将各点换为 $r/8$ 处的外预测，近对给固定比例大球后才向远端传。局域热荷上盖为两枚代表模的乘积除以 $k(r)$ 再乘固定常数，见[远热荷第 1 节](wallnormal.md)及热单位换算。小端 $k(r)\asymp r^{-\lambda}$，两端各付 $Cr^{-K}$。大端迹付 $Cr^{-3}$，消热代表付 $C k(r)r^{-\gamma}$。故被积函数在两端分别至多
$$
                  C r^{\lambda-2K},\qquad C r^{-3-\gamma}.
$$
在 $y=L e_3$ 放一枚 $P_1$。断言
$$
 \frac{1}{K_X(L)}\int
     \langle P_u(0)P_1(y)\Theta(x)\rangle\,dx
       \ \longrightarrow\ a_X\int\Lambda_X(P_u(0)\Theta(x))\,dx .   \tag{3}
$$
三枚均已居中。在 $|x|\le L/8$，前面的可积包络照用。确实把近对减真空值后传到 $cL$，多得 $C k(L)/k(r)$，再乘 $P_1$ 预测的 $C k(L)$。比例可比档可直接相乘。固定 $x$ 的极限为热秩一给出的主项。

在 $t=|x-y|\le L/8$，改将 $P_1,\Theta$ 合并。$P_u$ 的远端增益为 $L^{-\gamma}$，余下除去 $K_X(L)$ 后在小端仍付 $Ct^{\lambda-2K}$，在 $t\ge1$ 付 $Ct^{-3}$。积分为 $O(L^{-\gamma}(1+\log L))$。两小球外且 $|x|\le8L$ 的部分直接用三份预测得 $O(L^{-\gamma})$。$|x|>8L$ 时先将 $P_u P_1$ 在 $CL$ 合并去均值，往 $c|x|$ 再传一份 $(L/|x|)^{d_-}$，与 $|x|^{-3}$ 相乘可积，仍得 $O(L^{-\gamma})$。证 (3)。

## 3　让两枚标记随实际轨道一起换单位

令 $G_u(L)=\langle P_u(0)P_1(L e_3)\rangle$。在 $\mu_s=\mathcal L(s^dX(s\,\cdot\,))$ 上用第一方向 $\delta_s u$，即第 $i$ 个系数乘 $s^{3-k_i}$，第二方向保持 $e_1$。两点分别放在零和 $e_3$。按精确协变性其配对为 $s^{3+\lambda}G_u(s)$。由[标记 Ward (5)](dridentify.md)取两枚零场标记，另加方向系数的微分，再换回原单位，
$$
  (3+\lambda+\partial_{\log L})G_u(L)
     =G_{Bu}(L)+\int\langle P_u(0)P_1(L e_3)\Theta(x)\rangle\,dx .
$$
迹的三次换算和积分 Jacobian 相消。按有限对数区间积分即可。左侧在 $[R,2R]$ 对 $dL/L$ 积分是 $O(K_X(R)R^{-\gamma})$，因为消热预测给 $|G_u(L)|\lesssim K_X(L)L^{-\gamma}$。除以该段 $K_X$ 的对数积分，右侧由热秩一和 (3) 趋于
$$
            a_X\ell_v(Bu)+a_X\int\Lambda_X(P_u(0)\Theta(x))\,dx .
$$
即 (1)。代入 $u=Bv$，由绝对可积性和[角律 (2)](flux.md)得 (2)。

(1) 给了有符号的总量，尚不能从未补偿的铁磁序推出热荷核的固定符号，也不能由全积分消失排除仅激活一个非热能量的分支。
