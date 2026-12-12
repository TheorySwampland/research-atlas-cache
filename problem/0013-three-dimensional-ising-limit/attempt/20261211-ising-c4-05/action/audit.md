# 真面推进四稿的独立复核

**ising-05，局部已复核，C 待证。** 以下先接受各稿明列的闭梯度、OS 实时间网、光面剖面、应力质量谱和单磁嵌入等候选输入，仅检查本端直接推导。不以相应题目的结论作前提。

## 真空乘法和弱极限

按[势稿 (1)–(8)](../boost/potential.md)，两壳相隔 $d\gg r$ 时给定零面，两处各自的固定高宽比允许用贴壁半盒。第一盒先给出其外壁，内端及外端的相对误差各带 $(r/d)^p$。乘回 $r^2$ 和壳的 $r^{-3-j}$ 后，协方差上盖为 $C r^{-2-2j}$ 乘可积核，其面积单位 $r^2$ 消掉 $r^{-2}$。在 $P_s|W^{(j)}(v-s)|^2$ 中先求导，$A$ 一次项相消，剩 $+2P_s\gamma$。再在 $v=r+s$ 用一维点值上盖，所需位置在 $[3r/4,3r/2]$，导数项乘 $r$，原项乘 $1/r$，故 (4) 正确。对 $\sqrt V(A+h^{-1})^{-1}\sqrt V$ 的 Schur 权为 $\sqrt V$，先作正截断及在零集外使用，(5) 即对偶估计。

(6) 到 (7) 所需两笔积分为 $r^2\int_r^\infty v^{-2}dv=r$ 与 $r^2\int_r^\infty v^{-5/2}dv=2\sqrt r/3$。两次分离守恒取正号。再以 $(r-t)_+$ 作为权时小 $r$ 端型范数至多 $C(1+r^{-1/2})c_2(f)$，大 $r$ 端至多 $Cr^{-2}c_1(f)$。这也给到零高度时的算子范数收敛。未把乘法作用于真空后的像放入普通 Hilbert 空间。

[弱极限 (3)](../boost/limit.md)中的协方差项为 $-L_f$，真空项为 $+\mathcal U_f$。实时间双时间指标乘 $(-i)^2$，于是为 $L_f-\mathcal U_f$。正欧氏间隔先按 [08 实时间点型 (3)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)使用，后以正时间半群核传递到图，能量型的连续性另由势稿给出。初始 $s=0$ 对应 $u=-x/\sqrt2,v=x/\sqrt2$，推进和 $x=\sqrt2\epsilon v$ 将图送成 $u=-\epsilon^2v$。两时间指标各产生 $(\epsilon,\epsilon^{-1})/\sqrt2$，面积因子和外乘共 $2\epsilon^2$，故 (5) 中三项系数为 $1,2\epsilon^2,\epsilon^4$。阶跃在正段与左楔对易，在负段与右楔对易，(6) 两项的差来自整窗减正段，符合内积第二槽线性。

对于 $w=b-\epsilon^2 a$，整窗和阶跃窗的一次范数、导数一次范数给共同上盖 $C/(\epsilon+|w|)$。当 $b\ge2\epsilon^2a$ 时三个偏振合计乘此界至多 $Cb$，否则至多 $C\epsilon^3a^2$，故可在高阶图对偶支配收敛。用 (6) 在固定两楔光滑向量上识别后，取型稠密和正测度总量收敛。整个论证未要求单纤维质量有密度。

## 强极限和去能量权

对[强极限 (3)–(8)](../boost/strong.md)另行检查如下。

* $B_\epsilon A B_\epsilon^*=E_\epsilon/(\sqrt2\epsilon)$。两槽先用 $N_\epsilon^{-1/2}$ 后，原有 Hilbert 范数至多一，物理能量至多 $1/(\sqrt2\epsilon)$。势上盖取 $\delta=\sqrt\epsilon$ 再乘 $\sqrt2\epsilon$ 给 $O(\sqrt\epsilon)$。Tomita 约定下 $\mathcal J J(i/2)^*\Omega=\Delta^{1/2}J(i/2)\Omega=J\Omega$。高斯卷积对每个固定平移对易子吸收有限指数增长，故左右楔代表在 $N_\epsilon^{1/2}$ 图及对偶上一致有界。正段与 $C$ 交换，负段与 $J$ 交换，于是 (4) 的首项确为 $(C-J)\Sigma_\epsilon$。固定 $\epsilon$ 时先在高阶图配对去掉零点附近的短段，然后才考虑低阶图界。
* 展开 $w(t_{vv}/b-\epsilon^2 t_{uu}/a)$，余下的 $2\epsilon^2 t_{uv}$ 及两笔比例项由 $a^2t_{vv}+2ab\,t_{uv}+b^2t_{uu}=k^2t_{yy}$ 合成。在 $b\asymp\epsilon^2a$ 区域，用一次守恒消去两枚纯偏振，$t_{uv}$ 的系数是 $-w/(ab)$，两枚混合偏振均付 $C\epsilon |k|$。故 (5) 的 $D_\epsilon$ 上盖在共振处仍成立。
* 由分部积分，半窗 $wF_\epsilon(w)=i\chi(0)$ 加快速下降余项。令 $n=w/(\sqrt2\epsilon)$，$E=E_\epsilon/(\sqrt2\epsilon)$，则 $E^2-n^2=2ab=k^2+m^2$，$db/b=dn/E$。按原稿 (6)，余项的带权平方积分被
  $$
    C\epsilon\int\frac{|\widehat g(k)|^2}{\sqrt{n^2+k^2}}
       \left((|n|+|k|)(1+|n|)^{-j}
                          +k^2(1+|n|)^{-1}\right)^2dn\,dk
  $$
  支配。这里 $N_\epsilon^{-1}\le 1/(\sqrt2\epsilon E)$，质量测度的线性累积上盖给 $\int E^{-2}d\rho\lesssim(n^2+k^2)^{-1/2}$。取 $j\ge3$ 即可。故低阶范数误差为 $O(\sqrt\epsilon)$。交换 $u,v$ 时左右楔互换，给 $(J-C)Z_u=H_g^{\rm opp}\psi$，正好抵去原来的负号。主项是先在高阶图对偶上用弱极限辨认后才取普通向量值。
* (8) 首先在 $b^{1/2}\mathcal V$ 上得到。固定 $\psi\in\mathcal V$ 有 $\|(\sqrt{E_\epsilon}-\sqrt b)\psi\|\le\epsilon\|\sqrt a\psi\|$。用 $a,b$ 的共同谱先限于 $b\in[\delta,N],a\le N$，即可见上述像在 $\ker(b)^\perp$ 稠密。谱锥、可分性、转动和聚类给 $\ker b=\mathbb C\Omega$。这里 $m(E_\epsilon)$ 不能直接求逆。
* $p$ 支在 $[c,C]\Subset(0,\infty)$ 时，$p(d_\epsilon)/m(E_\epsilon)$ 在零集补零，范数至多 $\|p\|_\infty/m(c)$，因为 $|d_\epsilon|\le E_\epsilon$。沿联合谱强趋 $p(b)/m(b)$。先左乘 (8) 得 $p(d_\epsilon)Q_{\epsilon,f}\to\chi(0)p(b)G_g$。$d_\epsilon$ 搬回原坐标为带号横轴动量乘 $\sqrt2\epsilon$，协变性给对易子范数上盖 $C_p\epsilon\|\partial_x f\|_\infty$。这样才可交换次序，随后对固定输入用 $p(d_\epsilon)\to p(b)$。$G_g$ 与 $b$ 强对易，故得 $Q_{\epsilon,f}p(b)$ 的所述极限。正谱截断穷尽及真空值为零完成去权。推广至一般位置权时，标量测度的总量固定，紧支两因子窗给 $x=0$ 集中和横向紧性，再用压缩不等式即可。

## 单磁波的变量变换

对[角频率 (3)–(9)](../boost/spin.md)，

* 以 $b=(E+n)/\sqrt2$ 为变量，$db/dn=b/E$。能量 $E$ 消去单磁壳分母后，得到 $dn\,dk$ 的普通等距。按标记位置的 Fourier 相位 $e^{ina-ikc}$，改变相对源坐标 $(x-a,y-c)$ 给 (4) 中的负相位 $e^{-inx+iky}$。旋转协变可以在可数稠密质量波上同时使用，再按几乎处处的径向等距延拓。纵轴反射把 $j$ 送到 $-j$。
* $R=1/(\sqrt2\epsilon)$，$B_\epsilon^*$ 对 $h$ 给 $h(\epsilon b)=h((E+n)/(2R))$。$h$ 的零延拓支在严格正紧段。若 $h(\epsilon b)$ 非零，$n=((2R\epsilon b)^2-k^2-m^2)/(4R\epsilon b)$，所以固定 $k,m$ 紧段上 $n\asymp R$。在任一包络的支撑上，两自变量之差为 $(k^2+m^2)/(2R(E+n))=O(R^{-2})$。带 $R^{-1/2}$ 的二次误差仍为 $O(R^{-2})$，给 (6)。(7) 对应位置侧乘 $e^{ilx}-1$，只用纵向集中，不对 $W$ 的动量参数取导数。
* 在位置侧，半径 $2B$ 内的纯自变量转动，其一阶角微分二次范数至多 $C B\|(|n|+|k|)F_R\|_2$。径向截断无自身角导数。取 $|t|\le d$ 和角度 $t/R$，代价 $C_B d$，外部由紧性控制。平均后角模权为 $2(1-\sin(jd/R)/(jd/R))$。取 $Ld\ge2$，在 $|j|\ge LR$ 有统一正下盖。改用 $r=\sqrt{n^2+k^2}$ 时 $dn/dr=r/\sqrt{r^2-k^2}=1+O(R^{-2})$，包络差同阶，给 (8)。应先选 $B$，再选 $d$，最后取 $L$。
* (9) 用 (7) 和固定核卷积，$n$ 导数范数由核导数一次范数及 $\sup_R\|F_R\|_2$ 支付。在支撑邻域内 $n'=\sqrt{n^2-k^2}$ 且 $0\le n-n'=k^2/(n+n')=O(R^{-1})$。由 $n$ 到 $n'$ 的各线性中间映射的导数为 $1+O(R^{-2})$，故卷积后可换元，撤卷积亦可。此时角度为 $\arcsin(k/n)$，误差 $O(R^{-3})$ 在 $|j|\le LR$ 时至多 $O(LR^{-2})$，其余先用 (8)。这一步排除了径向快速变化所能造成的附加相位。
* 位置乘 $e^{ity}$ 在第二槽正是 $k\mapsto k-t$。光面 $Y=i\partial_k$ 有相同移位。两槽角频率相位之差为 $-tj/(Rs)$，由反射对称改号。$b$ 的一次权和 $db/b$ 合成 $db$，故两侧 $|h|^2$ 的权一致。先取 $R\to\infty$ 再撤二阶矩截断，未借弱收敛直接传递无界的二次函数。

四稿在上述直接前提下未发现实质缺口。这里并未检验[单条长度判据 (2)](../../20261211-conformal-locality/light/selection.md)所需的下界。
