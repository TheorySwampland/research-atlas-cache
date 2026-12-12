# 长方盒的分坐标凹性排除上折角

取任一实际切线 $Z$ 的固定正倍数。写 $C_Z(A)$ 为全正硬钉的磁荷。对长方盒只须用
$$
                    C_Z(A)=\lim_{t\to\infty}Q_Z(t\mathbf1_A).
$$
有限正场以有界密度逼近定义。上式由单调性与局部磁荷一次范数上盖存在。对正方体和相隔立方并，此定义与[硬钉稿 (1)](../../20261211-ising-kac-fold/extremal/capacity.md)相同。下文无需另证一般长方体的硬钉外律定理。

## 盒容量

令 $B$ 为单位坐标立方，$C_Z(B)=1$。若 $b(t)=C_Z(e^t B)$ 满足
$$
                b(s+t)\le b(s)b(t)\qquad(s,t\in\mathbb R),         \tag{1}
$$
则存在 $\Delta$ 使 $b(t)=e^{\Delta t}$。注意 (1) 包括反向伸缩。依赖 GHS 的只有以下第一步。

全正源磁荷次模，见[非负源合并稿](../defect/merge.md)首段。故对有界集合的指标有
$$
              C_Z(A\cup D)+C_Z(A\cap D)\le C_Z(A)+C_Z(D).
$$
可以先对同强度软源操作，再送强度至无穷。取两个在某轴方向均长 $l$、其它坐标投影相同的长方体，沿此轴错开 $0<s<l$，并与交在此方向的长度分别为 $l+s,l-s$。故
$$
      F(x_1,x_2,x_3)=C_Z\Big(\prod_{i=1}^3[0,x_i]\Big)
$$
对每个变量分别中点凹。用局部有界性升级为分别凹。任一内部小盒有一致的各坐标割线斜率界，逐轴移动得联合局部 Lipschitz。

令 $h=\log b$，它在零点附近 Lipschitz，且 $h(0)=0$。次可加性给
$$
        \lim_{t\downarrow0}\frac{h(t)}t=\sup_{s>0}\frac{h(s)}s=:p,\qquad
        \lim_{t\downarrow0}\frac{h(-t)}t=\sup_{s>0}\frac{h(-s)}s=:q .
$$
确实将 $s$ 拆为 $\lfloor s/t\rfloor$ 个 $t$ 及小于 $t$ 的尾，尾项为 $O(t)$。两极限有限，$p+q\ge0$。记 $e=(1,1,1)$，有
$$
          \lim_{t\downarrow0}\frac{F(e\pm te)-F(e)}t
                          =\begin{cases}p &(+),\\ q &(-).\end{cases}
$$
这是因为 $\log(1\pm t)=\pm t+O(t^2)$，且 $F(e)=1$。下面证明 $p+q\le0$。于是对任意 $s>0$，
$-h(-s)\le h(s)\le ps$ 且 $h(-s)\le -ps$，给出结论。

## 对角线上的两个半导数

更一般地，若 $F$ 在内点 $e$ 附近局部 Lipschitz 且分坐标凹，在方向 $v,-v$ 上的两个右方向导数存在，则二者之和非正。给出所需的初等证明。

先在小闭盒外用同一 Lipschitz 常数作全空间 Lipschitz 延拓，例如取全体由盒内点张开的上锥之下确界。不要求延拓仍分别凹。对 $T>0$ 写
$$
          U_T(x)=\frac1T\int_0^T e^s
                             [F(e+e^{-s}x)-F(e)]\,ds .
$$
它们是共同 Lipschitz 且在零点为零的函数。取局部一致极限子列得 $U$。固定任意紧集时，只有有界长度的初始积分可能不分别凹，故 $U$ 分坐标凹。把 $s$ 平移 $\log a$，两端有限区间的平均贡献在极限消失，得 $U(ax)=a U(x)$ 对所有 $a>0$ 成立。两枚已有的右导数分别等于 $U(v),U(-v)$。

最后任意全空间 Lipschitz、一次正齐次、分坐标凹的 $U$ 都有过原点的线性上盖。对维数归纳。写 $x=(t,z)$，$c=U(1,0)$。对固定 $z$，$U(t,z)-ct$ 关于 $t$ 凹，在 $t\to+\infty$ 时由上下 $\pm \operatorname{Lip}(U)|z|$ 夹住，因此在整条直线上非减。故
$$
                 U(t,z)\le ct+V(z),\quad
                 V(z)=\lim_{s\to+\infty}[U(s,z)-cs].
$$
$V$ 仍 Lipschitz、分坐标凹、一次正齐次，维数少一。零维平凡，归纳即得线性上盖。相反方向相加便有 $U(v)+U(-v)\le0$。这个论证只给已有两个方向导数时的约束，没有无条件假定长方体容量沿对角线可微。
