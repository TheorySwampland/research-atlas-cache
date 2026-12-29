# 若原磁场共形，热场是下一枚偶标量初级场

本页起暂加一项未证前提。指定同一条实际临界磁切线 $X$，假设其磁矩有[Comparator E](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#e-共形量子场论)中的协变性。亦可另接 t16w [尺度到共形](../20261211-conformal-locality/ward/sum.md)的候选推导后只假设该条切线满足 D。两者均**未在本端证明**。采用[短距展开 (1)–(2)](ope.md)，$s=\Delta_\sigma$，$e=\Delta_\epsilon$ 按[热单位乘法性](limit.md#若同一磁切线满足-d)。先保留原磁热单位，记
$$
      M(r)=m r^{-s},\qquad P(r)=p r^{-e},\qquad m,p>0.
$$
第一式由 D，第二式由热单位换尺。$1/2<s<3/4$、$2s+\gamma\le e\le d<2$。不假设 $e<3/2$。

## 从磁场变换律得到全部热插入

令 $g$ 为三维 Möbius 变换，$g^*\delta=\Omega_g^2\delta$。对 $\Phi_i\in\{\sigma,\epsilon\}$，维数分别为 $\delta_i=s,e$，有
$$
 \boxed{\qquad
    \big\langle\prod_i\Phi_i(g x_i)\big\rangle_{\rm E}
      =\prod_i\Omega_g(x_i)^{-\delta_i}
             \big\langle\prod_i\Phi_i(x_i)\big\rangle_{\rm E}.
         \qquad}
 \tag{1}
$$
各点互异并避开极点。先由[热荷换尺](limit.md#由热臂直接得到的尺度关系)与局部磁平方定义，对所有分离的混合核已有伸缩律。于是 $C_{\sigma\sigma}^\epsilon(r)=B r^{e-2s}$，$B>0$。对任一其余位置均与 $z$ 分开的混合乘积 $F$，有
$$
    \langle\epsilon(z)F\rangle_{\rm E}=
      \lim_{x,x'\to z}\frac{\langle
          [\sigma(x)\sigma(x')-M(|x-x'|)^2] F\rangle_{\rm E}}
                  {B |x-x'|^{e-2s}} .
 \tag{2}
$$
由[短距稿 (4)](ope.md)的外部版本即可，不限制趋近方向。分离插入随中点连续。若 $F$ 已含若干热标，可各自先在互不接触的局部壳上投影，再用格距极限。

对热标数归纳。将 (2) 的两个磁点一起变换，真空扣项也按完全相同的两磁因子变换。分母中距离比趋于 $\Omega_g(z)$，连同两磁权恰给 $\Omega_g(z)^e$。这证明 (1)。不需要能量对角处有无接触项的选择。

## 两点单位一的系数

临时记 $\sigma_1=\sigma/m,\epsilon_1=\epsilon/p$。则
$$
 \begin{aligned}
 \langle\sigma_1(x)\sigma_1(y)\epsilon_1(z)\rangle
       &= f_{\sigma\sigma\epsilon}
              \frac{|x-y|^{e-2s}}{|x-z|^e|y-z|^e},\\
 \langle\epsilon_1(x)\epsilon_1(y)\epsilon_1(z)\rangle
       &=\frac{f_{\epsilon\epsilon\epsilon}}
                    {|x-y|^e |y-z|^e |z-x|^e},\\
              f_{\sigma\sigma\epsilon}&= Bp/m^2>0 .
 \end{aligned}
 \tag{3}
$$
这些式子由 (1)、有序互异三点的传递性与[远端定义 (1)](ope.md)给出。特别在原单位中 $C_{\sigma\epsilon}^\sigma(r)= f_{\sigma\sigma\epsilon} p\,r^{-e}$，两个融合次序的初级系数相同。$f_{\epsilon\epsilon\epsilon}$ 是确定的实数，此处未定符号。

## 紧支有限温度剖面

设 $b$ 是有界紧支时空剖面，$f$ 为磁源，支撑均与极点有正距。定义
$$
              b'(gz)=\Omega_g(z)^{e-3} b(z),\qquad
              f'(gz)=\Omega_g(z)^{s-3} f(z).
$$
则[体整函数 (3)–(4)](volume.md)精确满足
$$
 \boxed{\qquad
        \mathcal D(b;\exp X(f))=\mathcal D(b';\exp X(f')) .
         \qquad}
 \tag{4}
$$
因为每一配对项在互异点都保留所有热权，且被扣下来的 $K_X$ 同样按两枚 $e$ 变换。保持全体部分配对之和后才积分，由[三维配对](pair.md)的绝对可积性作换元和逐项求和。磁窗与热窗可重叠，极限没有附加接触权。故真实归一化磁律也满足相应变换。这只陈述**完整协方差扣除**的泛函，若改取[演化的线性时间标量](duration.md)，还须照该页变换剩余真空标量。

## 径向谱中的位置

采用 t16w [径向空间 (1)–(3)](../20261211-conformal-locality/radial/space.md)的球面反射和传递。写 $D$ 为该页径向生成元，$|\sigma\rangle,|\epsilon\rangle$ 取原点的单位归一初级态。它们有范数一、能量 $s,e$。事实上球内磁点由收缩窗逼近，球内热点用[局部磁平方](square.md)，反射后由 (1) 及分离二点得到互相内积，原点可由先离心再趋原点取得，核在球内两个位置为
$$
              (1-2x\cdot y+|x|^2 |y|^2)^{-\delta},
              \qquad \delta=s,e .
$$
热点的反射约定可先用 (2) 在接近原点的非零位置算，反演后近对归一化由同式给出。伸缩直接给能量。对 $r<1$，$n$ 为单位方向，
$$
     \langle\epsilon|\,[\sigma_1(0)\sigma_1(rn)]\rangle
                         = f_{\sigma\sigma\epsilon}\, r^{e-2s}.
$$
故径向磁四点中到此态的投影权为 $f_{\sigma\sigma\epsilon}^2 r^{2e-4s}$。它是实际磁 Hilbert 空间的投影，非额外引入的希尔伯特直和分量。

在翻号偶、去常数子空间上，$e$ 是单重底能量，其余谱至少为 $e+\zeta$。在奇子空间上相应为 $s,s+\zeta$。对任意固定严格球内磁多项式 $F$，向内缩小 $r$ 倍后，在两非平凡扇区分别用[热秩一 (1)](../20261211-tangent-uniqueness/thermal/rank.md)、[磁秩一 (2)](../20261211-tangent-uniqueness/higher/signed.md)投向单位球外。反射配对给出 $e^{-tD}[F]$ 在相应首态线的正交补上范数至多 $C_F r^{\delta+\zeta}$，$t=-\log r$。确实去首项后的外读数可取任意单位球面二次均方向量，其一次范数至多一。原格界先对有界柱函数传递，再以球面 $\mathcal G$ 代表作逼近。投影前的 $E|F|$ 在伸缩下不变。首项为原点插入，按以上核和远端荷认出。用谱定理与这些多项式的稠密性即可。此项只有严格正隙，未把下一偶标量排到三以上。
