# 以整锥的标准部分消去混合导数

本端 ising-c4-07，Lacia。采用[迹到剪切 (1)](cross.md)、[第一迹槽为零虚度 (1)](../metric/trace.md)、[物理双槽校准](../metric/output.md)、[截锥模公式 (1)](../../20261211-ising-c4-08-even-spectrum/parabola.md)、[整锥的标准直和部分](../orbit/entropy.md)、[整锥等号 (3)](../orbit/huygens.md)及各自上游候选。保持 $K_*=0$、不变概率、$A>0$。**不要求整个未来锥是真空分离的。**

## 结果

沿用[全部位置读数](kernel.md)的系数 $a,c$，则
$$
 \boxed{\qquad
            a=-3c,\qquad 0<\tau:=24c<1 .
            \qquad}                                                 \tag{1}
$$
因此
$$
 \boxed{\begin{aligned}
     J_\ell^*\kappa J_\ell
        &= A(-\partial_M^2+2(1-\tau)/M^2),\\
     J_\ell^*\kappa J_t&=-A(1-\tau) M^{-2},\\
     J_\ell^*\nu(q) Z^\ell&=A(1-\tau)\frac{q^2}{M^2+q^2},\\
     \langle Z,\nu(1)Z\rangle&=\pi A(1-\tau)/8.
 \end{aligned}}                                                      \tag{2}
$$
本页证明的关键是剪切读数中的一阶项。只用两种模生成元的压缩极限，若没有下一节对非标准部分的排除，不能直接将其置零。

## 真空支撑和双迹波

令 $H$ 为整未来锥闭实空间，$N=H\cap iH$，$E$ 为 $N^\perp$ 的投影。按[整锥中心稿 (5) 前](../orbit/entropy.md)，$E$ 约化全部物理平移、正时向 Lorentz 群、中心及伸缩。特别在正质量表示，它约化静止自旋，以下 $\Pi_{\pm2}$ 表两枚自旋 $\pm2$ 的合投影。因 $K_*=0$，迹虚时波以及全部迹单插入真空波均在 $E$ 内，而且
$$
                  e^{itD_+}J_\ell F=e^{itD_{\rm g}}J_\ell F         \tag{3}
$$
对所有单插入波成立，$D_+$ 是 $E$ 上整锥的模生成元，$D_{\rm g}$ 是几何伸缩。确实[等号稿](../orbit/huygens.md)的剩余群固定一份虚时点波，且与所有平移交换。单个虚时点波的物理平移张成在 $J_\ell$ 列中稠密，它在各正质量点的系数是非零的 $-M^2e^{-p^0}$。

还需两插入波在 $E$ 内。逐条切线，令 $\mathcal M$ 为增广网的整个未来锥代数，$e$ 为投到 $\overline{\mathcal M'\Omega}$ 的投影。这就是 $E$ 的纤维投影。具体第一图块的特征值一空间是 $N$，也就是 $(1-e)\mathcal H_{\rm phys}$，证明见 [02 的支撑识别](../../20261211-ising-c4-02-entropy/axis.md#由单场波得到真空分离)，该证明只用代数循环性。单插入等式通过可数测试和中心分解给几乎处处 $e\Theta(f)\Omega=\Theta(f)\Omega$。

取 $C\in\mathcal M$ 且 $C\Omega=0$，以向未来的紧支光滑时间窗卷积共轭得到 $C_g$。有 $C_g\in\mathcal M$，$C_g\Omega=0$，且所有能量迭代对易子有界。因此 $C_g\Theta(f)\Omega=0$，这里用 $C_g e=0$。若 $f$ 支在未来锥内，则 $C_g\Theta(f)$ 在光滑能量域的乘积闭包从属于 $\mathcal M$，且消灭真空。可直接取 $\Theta(f)$ 的局部闭包再乘有界 $C_g$ 并闭包，因伴随含整个光滑能量域所以可闭。对支撑投影的性质用极分解，任何消灭真空的这类从属算子都在 $e$ 上为零。因而
$$
                        C_g\Theta(f)\Theta(l)\Omega=0 .
$$
这里对第二槽只用单插入性质和两槽共同能量域。解除磨光并取 $C=1-e$，得双迹波在 $e$ 内。以共同未来平移将两窗移入锥中，再用 $e$ 的平移不变性撤回，得到全部双迹波的断言。亦可对截面直接作同一证明。

## 非零自旋方向的接触

在输出正质量紧片上将共同因果振幅投到 $1-E$。双迹的分离部分为零，由上节对两个顺序的乘积及其 Euclidean 延拓均成立。因此只余相对坐标为零的接触。按[双槽的对角阶数](../metric/double.md#欧氏对角阶数)和[对全输出的延拓](../metric/output.md)，它在相对动量中至多一次。也可在真实硬界的开集上以严格次二次增长排除二次及以上。两迹插槽交换，对相对变量 $k-p/2$ 偶，故仅余与 $k$ 无关的项。两个槽都是 Lorentz 标量，在输出静止系，该项只能在自旋零。

按[双迹式 (1)](../metric/trace.md)，令 $F_r(M)=M^2/(M^2+r^2)$，在正长度处用 $L_r=J_\ell F_r$。由于 $J_\ell$ 的像在 $E$ 内，得到
$$
          (1-E)\Pi_{\pm2}\kappa L_r=0 \qquad (r>0).
$$
在零虚度公式选给定的 $n$ 适配标架时，上式仍然成立，因为所有适配变换都保持这两投影。以正质量紧片穷尽后为真正的向量等式。两个 $r$ 的差取普通 $H_2=-\partial_M^2+2/M^2$ 图极限，使用[图稠密性](cross.md#图稠密性)即得
$$
           (1-E)\Pi_{\pm2}\kappa J_\ell f=0
                     \quad(f\in\operatorname{Dom}H_2).              \tag{4}
$$
这里取了两个参数的差，避免对不衰减的 $F_r$ 自身主张全质量图性质。证明对任意非零自旋投影相同。

## 切面趋向无穷

采用 $2du\,dv-dy^2$，$a_{\rm tr}=(M^2+k^2)/(2b)$，$B=-ib\partial_b$，$Y=i\partial_k$，$Q=b(Y^2+\kappa)$。对 $C_s=V_+\cap\{u<s\}$，按截锥公式共轭平移，有
$$
   K_s=-\frac1{2\pi}\log\Delta_{C_s}
           =B+s a_{\rm tr}
             -\frac1{2s}e^{is a_{\rm tr}} Q e^{-is a_{\rm tr}} .   \tag{5}
$$
只在以下共同域用此式。取 $F$ 关于 $(b,k,M)$ 光滑紧支，$b,M$ 离零。$J_\ell F$ 属于 $B,a_{\rm tr}$ 的域，平移后属于 $Q$ 的域，由 $\|\kappa J_\ell f\|\le\sqrt A\|H_2 f\|$。所以可以直接对截锥酉群乘积求强导数，得到 (5) 在 $J_\ell F$ 上成立。

有一致界
$$
                    \sup_{s\ge1}\|K_s J_\ell F\|<\infty.           \tag{6}
$$
先用 $H_2$ 代替 (5) 中的 $\kappa$，即将最后一项改为 $J_\ell$ 乘参考算子。将 $-\partial_k^2-\partial_M^2$ 微分到相位上，两次命中相位的项恰消 $s a_{\rm tr}$，其余至多有界。余差用位置压缩 (2) 及四阶矩上盖
$$
   \|(\kappa J_\ell-J_\ell H_2)f\|^2
        \le 24A(c-a)\,\Re\langle H_2 f,M^{-2}f\rangle .
$$
该式直接展开平方，先在紧支正质量内使用即可。取 $f=e^{-is a_{\rm tr}} F$ 后右边为 $O_F(1+s^2)$，(5) 中还除以 $2s$，得 (6)。

第一图块 $R_s=(1+e^{-2\pi K_s})^{-1}$ 强趋于整锥第一图块 $R_\infty$，因区域递增且穷尽。对 $E$ 中任一向量 $\xi$，
$$
         \lim_{s\to\infty}\langle\xi,K_s J_\ell F\rangle
                         =\langle\xi,D_+ J_\ell F\rangle .          \tag{7}
$$
确实 $E$ 上 $R_\infty$ 无端点特征值。以支在 $(0,1)$ 内的连续截断先乘 $\xi$ 的 $R_s$ 谱，再因 $x\mapsto (2\pi)^{-1}\log(x/(1-x))$ 在截断内连续得到极限。去掉截断的上极限误差由 (6) 乘 $\xi$ 在 $R_\infty$ 两端的范数控制。最后用 (3) 及 $J_\ell F$ 在几何伸缩的域内。整个空间的谱端点并未在此忽略。

## 剪切极限

取 $\xi=E J_t G$，$G$ 与 $F$ 同类。由 (3)，(7) 的右边为零，因真实迹列受 $D_{\rm g}$ 保持。由 (4) 和 (5)，左边的 $E$ 可以去掉，因 $J_t G$ 在 $\Pi_{\pm2}$ 内。再由[混合导数 (1)](cross.md)的伴随，正质量紧片上
$$
       J_t^*\kappa J_\ell=A M^{-2}(-h-n+n M\partial_M).
$$
将唯一的一次微分作用到 $e^{-is a_{\rm tr}}$ 上，(5) 得
$$
       \lim_{s\to\infty}\langle J_t G,K_s J_\ell F\rangle
                        =\frac{i A n}{2}\langle G,F\rangle .
$$
任取 $G=F\ne0$ 即知 $n=0$。由 $n=-6c-2a$ 和另外两份严格不等式 $12(c-a)>0,\ m-n>0$ 得 (1)–(2)。尚缺排除 $0<\tau<1$ 的步骤。
