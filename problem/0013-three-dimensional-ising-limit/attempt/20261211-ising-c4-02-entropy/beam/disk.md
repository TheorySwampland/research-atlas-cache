# 欧氏球内读数在外侧平面的低质量波

Lacia，ising-max-02。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态，固定任一实际磁切线 $X$，$K_X(1)=1$。用 t16v [片迹的两个条件比较][sub]（Git blob 01a57bbb6e68）、t16x [锐面实时间网 (1)–(5)][net]（6df29cc14008）、[模能量 (1)](../domain.md)（5a6c0dfdbf11）、[跨楔域的证明](../review/domain.md#跨楔的二次域)（35c15bad9e21）、[全自旋短长度 (1)](../glancing/uniform.md)（2442d899）及各自候选前提。此处关键是 $\alpha>1/2$ 而 $\delta_+=\beta-1/2<1/4$。不使用球的模协变。

## 一枚平面

$F$ 为只读欧氏单位开球的二次可积量，翻号奇，$\|F\|_2\le1$。令 $v_t$ 为给定时间 $t>1$ 的完整平面时 $F$ 的条件均值，按平移视为真空 Hilbert 空间的向量。用 $H$ 表普通时间能量，
$$
             v_{t+s}=e^{-sH}v_t,\quad
      H=(a+b)/\sqrt2,\qquad 2ab=M^2+k^2 .
$$
取 $b>0$ 适配标架，外坐标为 $(b,k)$，测度 $db\,dk/b$ 在固定常数下使用，$M$ 为内部质量。记 $\Phi=J_X1,\ h(u)=\sqrt{K_X(1/u)/u}$。写 $E_u=\mathbf1_{M\le u}$。固定
$$
                   0<\eta<\min(\eta_{06},1/4-\delta_+).
$$
则对 $0<d\le1,\ 0<\tau\le1$，在 $b\ge d$ 存在标量函数 $f_\tau(b,k)$ 使对 $0<u\le1$ 有
$$
 \boxed{\begin{aligned}
       \|f_\tau\|_{L^2(b\ge d)}
                 &\le C(d\tau)^{-C},\\
       \|\mathbf1_{b\ge d}E_u
                   (v_{1+\tau}-f_\tau\Phi)\|
                 &\le C(d\tau)^{-C} u^\eta h(u).
 \end{aligned}}                                                      \tag{1}
$$
这一次没有额外的 $k$ 小窗。$f_\tau$ 由第二行唯一确定，换下端时相容。所有常数可在全部切线上共用，允许 $F$ 随指标变化。

## 条件平面分片

把 $v_{1+\tau/2}$ 按平面上半边长 $L=1,2,4,\ldots$ 的同心方片作递增条件期望差，首片取条件期望。记各片为 $A_L$，按乘法读。则
$$
               \|A_L\Omega\|=\|A_L^*\Omega\|
                         \le C L^{-\alpha}.                         \tag{2}
$$
确实给定半边长 $L/2$ 的方片后，球内记录与平面上方片外的记录仍有对数相对密度 $O(L^{-\alpha})$，用[片迹稿][sub]第一个连续场比较。到已给资料的间隙可趋零，球至余片的正距与 $L$ 可比，故对 $\tau$ 一致。由此两次条件均值之差在绝对值下至多
$C L^{-\alpha}\mathbb E[|F|\mid X_{\rm 小片}]$，取二次范数得到 (2)。有限个小 $L$ 直接收缩。乘法可不有界，先截断再取二次极限，复数读数分成实虚两项。若为保持翻号而截断，取奇截断即可。锐面乘法从属于稍大菱形代数。

## 每片只付二次长度

令 $w_L=e^{-(\tau/2)H}A_L\Omega$，$B=b(Y^2+\Lambda^2)$，$Y=i\partial_k$。则
$$
            \|w_L\|\le C L^{-\alpha},\qquad
            \|B w_L\|\le C L^4\tau^{-3}L^{-\alpha}.                 \tag{3}
$$
为证第二式，用原点的普通楔与切口 $c y^2$ 的截锥，$c=c_0/L$，$c_0$ 充分小。两区域和各自对区均含半径大于原定位半径两倍的菱形，中心距原点 $O(L)$。由模能量 (1) 的指数上盖积分，两份模生成元在 $w_L$ 上的范数各至多 $C(L/\tau)^3 L^{-\alpha}$。由[跨楔域证明](../review/domain.md#跨楔的二次域)所用的仿射群等式，两生成元差在共同域上为 $cB$。这里只乘了正热时，不要求 $A_L$ 关于平移可微，也不要求方片本身位于所取的楔内。

取 $\mathcal L_R=\mathbf1_{\Lambda\le R}$。在 $b\ge d$ 由 (3) 及 $b\Lambda^2\le B$ 的强对易得
$$
   \|\mathbf1_{b\ge d}(1-\mathcal L_R)w_L\|
          \le C L^{-\alpha}\min(1,(T_L/R)^2),
                 \qquad T_L=d^{-1/2}\tau^{-3/2}L^2 .                \tag{4}
$$
仅用到 $\Lambda$ 图中的这个尾界，因此未主张总平面条件量有普通模对数图。

## 取首项

在 $b\ge d$ 对 $w_L$ 取 $\Lambda\le1$ 及 $r/2<\Lambda\le r$ 的二幂分片，首片记作 $r=1$。对每片 $w_{L,r}$ 在内部空间上用短长度首项，按外坐标直积分。其系数 $f_{L,r}$ 及误差为
$$
 \begin{aligned}
      \|f_{L,r}\|_2&\lesssim r^{\delta_+}\|w_{L,r}\|,\\
     \|E_u(w_{L,r}-f_{L,r}\Phi)\|
         &\lesssim h(u) u^\eta r^{\delta_++\eta}\|w_{L,r}\|.
 \end{aligned}
$$
这里 $ru>1$ 时由普通范数和第一式直接得第二式，因为 $h(u)\ge c/h(1)\cdot h(1/r)$。$ru\le1$ 时使用滑动幂 $1/h(1/r)\lesssim r^{\delta_+}$。以 (4) 求和，所需总量至多
$$
              C\sum_L L^{-\alpha} T_L^{\delta_++\eta}
                                \le C(d\tau)^{-C}.
$$
收敛正用 $2(\delta_++\eta)<1/2<\alpha$。由此证 (1)。两份候选系数相减，用 $\|E_u\Phi\|\asymp h(u)$，送 $u\downarrow0$ 即得唯一性。特别地，对平面条件量做普通角投影或另加任意有界外变量窗时，不必为每一角次重新选择远端逼近精度。

[sub]: ../../20261211-tangent-uniqueness/fk/subplane.md
[net]: ../../20261211-ising-kac-fold/modular/energy.md
