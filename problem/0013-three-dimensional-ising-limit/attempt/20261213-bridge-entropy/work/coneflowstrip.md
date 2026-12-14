# 由真正的实热临界波恢复截锥临界系数

## 1　同一向量的两个矩

用[实热单调稿第 3 节](coneflow.md)、[质量分辨 (1)](coneupper.md)和[秩一首项 (1)–(2)](coneuppersecond.md)的候选前提，固定一份正磁权概率，全部计算在同一增广网的正质量直积分。沿用 $R_z=e^{Q/(2z)}e^{-zH/2}\Phi$ 的局部含义及 $D_E=\mathcal E(1)$，$\Phi=J1$ 归一如前页，$V_s$ 为伸缩，$V_sJ f=J[s^\delta f(s\cdot)]$。定义 $D$ 和 $L$ 为
$$
    V_{e^{u/2}}=e^{iuD},\qquad
    L=\lim_{T\to\infty}T^{1+\delta}\bar k'(T) .
$$
$D$ 是在物理内部空间上作用的几何伸缩生成元除以二。这里不使用[上轮导数稿](rgplusmean.md)的辅助 Gram 分解。

**候选定理。** $D_E=\infty$ 时 $L=\infty$。$D_E<\infty$ 时取实热临界向量 $W=W(1)$，即
$$
   H(v,R_1)=\langle Mv,W\rangle
$$
对有限长度的 $M$ 图测试成立。$\eta$ 是 $W$ 对 $D$ 的正谱测度。则
$$
   \boxed{\qquad
     D_E=\int d\eta(p),\qquad
     2^\delta\Gamma(\delta)L
         =\int\cosh(\pi p)\,d\eta(p) .
           \qquad}                                                 \tag{1}
$$
第二项可无穷。特别，只要 $L<\infty$ 且支撑含非固定场，
$$
             0<D_E<2^\delta\Gamma(\delta)L .
$$
$D_E=0$ 当且仅当该权只看到固定点。式 (1) 把[实热次项 (6)](coneflow.md)和光锥导数联系到同一个**真输出**，也给出了所需反方向控制的精确强度。特别，若对此热波的伸缩有复宽度 $\pi/2+\epsilon$ 的统一范数控制，则由插值，
$$
  2^\delta\Gamma(\delta)L
        \le D_E^{2\epsilon/(\pi+2\epsilon)}
            \left(\int\cosh((\pi+2\epsilon)p)d\eta(p)
                   \right)^{\pi/(\pi+2\epsilon)}.                    \tag{2}
$$
式 (2) 的宽度假设未取得。其证明用实结构使 $\eta$ 偶，再对单边指数矩用 Hölder。

## 2　以真质量测试延拓至整条对数带

取 $v$ 有有限长度支撑，且在所有质量幂的域中。记此类测试为 $\mathcal T_0$。$H v$ 支在同一长度带，$M\mathcal T_0$ 在正质量空间稠密，由[逐切线测试第 2–3 节](coneupperwave.md)的有限传播磨光和[实热稿第 3 节](coneflow.md)的图逼近。定义
$$
       G_v(z)=H(v,R_z)=\langle Hv,R_z\rangle,\qquad \Re z>0 .
$$
只读 $Hv$ 支撑所在的长度带。它全纯并在非零虚轴连续取边值，方法同上述逐切线稿。先说明在闭右半面有
$$
           |G_v(z)|\le C_v (|z|+|z|^{-1})^{C_0}\qquad (z\ne0).     \tag{3}
$$
当 $\alpha=\Re(1/z)\le1$ 时，把正指数移到 $Hv$ 一侧，在固定带上插光滑紧截断。所得 $M$ 图范数至多 $C_v(1+|z|^{-1})$，由长度乘子界，因为乘子的上确界有界。另一侧 $w_z$ 在 $M$ 图对偶一致有界。当 $\alpha>1$ 时，记带上端为 $b$，将 $e^{\alpha Q}$ 在 $\Lambda>b$ 取常值 $e^{\alpha b^2}$。该乘子非降，故可用[实热稿第 3 节](coneflow.md)的参考长度尾控制，
$$
      \|\mathbf1_{\Lambda\le b} R_z\|^2
         \le |z|^{-2\delta}
              \int_0^\infty r^{2\delta-1}
                     e^{-\alpha(r^2-b^2)_+}dr
         \le C_b |z|^{-2\delta}.
$$
这给 (3)。

记
$$
      Y_\epsilon=M e^{iQ/2}w_{\epsilon-i},\qquad \epsilon>0 .
$$
由[秩一首项 (2)](coneuppersecond.md)和其后的无限分支，
$$
            \lim_{\epsilon\downarrow0}\|Y_\epsilon\|^2
                   =2^\delta\Gamma(\delta)L .                       \tag{4}
$$
确实取 $f_*(m)=e^{-m^2/2}$，$s=1/\epsilon$，$s^{-\nu}E_s(f_*)=\|Y_\epsilon\|^2$，用 $M V_{\sqrt s}=s^{-1/2}V_{\sqrt s} M$ 及 $Q V_{\sqrt s}=s V_{\sqrt s}Q$ 即得。

先假设 $L<\infty$，写 $A^2=2^\delta\Gamma(\delta)L$。由 (4) 和边界定义，
$$
      |G_v(-i)|=\lim_{\epsilon\downarrow0}
                    |\langle Mv,Y_\epsilon\rangle|
                             \le A\|Mv\| .
$$
另一端由同一伸缩空间的实结构得到。由 $R_{r z}=r^{-\delta/2}V_{\sqrt r}R_z$，$r>0$，两侧全部边值满足
$$
    |z^{(1+\delta)/2}G_v(z)|\le A\|Mv\|,\qquad z\in i\mathbb R\setminus\{0\}.
$$
改 $z=e^w$，在 $|\Im w|<\pi/2$ 上乘 $e^{-\epsilon w^2}$，用 (3) 去掉矩形左右端，再令 $\epsilon\downarrow0$。整个开带有同一上界。因此 $D_E<\infty$，并有一致有界的全纯向量 $Z(w)$ 满足
$$
      \langle Mv,Z(w)\rangle=e^{(1+\delta)w/2}G_v(e^w).
$$
全纯性由稠密测试与局部有界性取得。实轴上 $Z(u)=e^{iuD}W$。先投到 $D$ 的有限谱带，再作唯一解析延拓并去谱带，可知
$$
        Z(w)=e^{iwD}W,\qquad
          \int e^{\pm\pi p}d\eta(p)\le A^2 .                       \tag{5}
$$
两端上界由靠近边界的 Fatou 引理。尚须证明这一处不丢能量，不能把 (4) 的弱检出直接读成强极限。

## 3　临界角的强恢复

现在只设 $D_E<\infty$ 且 $\int\cosh(\pi p)d\eta(p)<\infty$，不预设 $L$ 有限。则
$$
     W(z)=z^{-(1+\delta)/2} e^{i(\log z)D}W
$$
在右半面为全纯向量，在两侧非零实边界参数 $z=\pm i r$ 连续取值。由实轴的伸缩式与唯一延拓，$G_v(z)=\langle Mv,W(z)\rangle$。该等式在内部按长度紧支测试的 $M$ 图连续性允许 $v\in\mathcal T$。

取 $z=\epsilon-i$，令 $\alpha=\Re(1/z)=\epsilon/(1+\epsilon^2)$。则
$$
       e^{iQ/2}w_z
         =e^{i\epsilon\alpha Q/2} B_\alpha R_z,\qquad
                 B_\alpha=e^{-\alpha Q/2}.
$$
如[实热稿 (8)](coneflow.md)，
$$
          \|M B_\alpha R_z\|
                \le\|W(z)\|+C\alpha^{\nu/2}.
$$
确实此处参考长度尾给
$\|B_{\alpha/2}R_z\|^2\le C |z|^{-2\delta}\alpha^{-\delta}$，其余只用二窗分割及型测试。正指数去截断可先取 $\alpha$ 的一半余量，沿用实热稿 (2) 后的指数尾及乘子平方等式。现在 $|z|\asymp1$，额外的酉相位由质量相位公式使范数至多再增
$\epsilon\alpha\|\Lambda B_\alpha R_z\|\le C\epsilon\alpha^{\nu/2}$。故
$$
               \limsup_{\epsilon\downarrow0}\|Y_\epsilon\|
                            \le\|W(-i)\| .
$$
另一方面每个 $M\mathcal T_0$ 测试的边界值都是与 $W(-i)$ 的配对，得到 $Y_\epsilon\to W(-i)$ 强收敛。连同 (4) 给 $2^\delta\Gamma(\delta)L=\|W(-i)\|^2$。实结构与 $V_s$ 对易，因此反转 $D$，又 $W$ 实，得 $\eta$ 偶。结合 (5) 就得到 (1)，包括任一项发散时的断言。

最后，正质量上的 $D$ 无本征值。若有非零本征矢，则它的 $M$ 谱有限测度在所有正倍率下不变，逐个二幂段即得矛盾。因此任何非零 $W$ 都给严格大于实热能量的端点指数矩。结合[磁权导数稿 (1)](rgplusmean.md)得所述严格性。

## 4　限制

式 (1) 是正权下的比较。若仅有临界实热耗散有限，伸缩谱仍可能没有临界的指数矩。即使这一矩有限且非零，整份光锥主项仍是 $T^{-\delta}$ 量级。实热耗散的单调号固定一个物理热尺度 $c$；把热尺度一起缩放会重新引入正权因子。因此还没有从归一后的临界实热流证明伸缩轨道停止。
