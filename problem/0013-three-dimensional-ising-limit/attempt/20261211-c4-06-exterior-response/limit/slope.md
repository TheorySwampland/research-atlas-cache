# 有号位置一次矩已由有理和式确定

Lacia，ising-c4-06。沿用[变谱核 (1)–(5)](kernel.md)的候选输入，另用 [02 单纤维有理和式 (3)](../../20261211-ising-c4-02-entropy/balance/rational.md) 同一稿的另一行。下面的直接推导无须 [07 真实转动型](../../20261211-ising-c4-07-radial-comparison/wave/transfer.md)。结果是[逐枚切线一次矩 (1)](rotation.md)已经包含在二动量核与有理和式中，故单用该压缩后的一次矩无法再增加剪切谱约束。

## 动量式

记
$$
 K(q,r,t)=\langle Z_q,\nu(t)Z_r\rangle,\quad
 k=q-r,\quad p=qr,\quad z=M^2,\quad
 A=q^2+z,\ B=r^2+z,\ C=k^2+z.
$$
对于 $q,r\ne0$，
$$
 \boxed{\begin{aligned}
 \partial_t K(q,r,k)
   &=\int\frac{kz[2z(z+p)-3zk^2-k^4]}{4ABC^2}\,dD_X(M),\\
 p^2\partial_t K(q,r,k)
   &=- p L'(k)-k(L(k)-L(q)-L(r)),\qquad
      L(s)=\int\frac{s^4}{4(s^2+z)}\,dD_X(M).
 \end{aligned}}                                                     \tag{1}
$$
第三变量偏导在 $t=k$ 取值，前两个变量固定。由质心，$|\nu'(t)|\le |t|\Lambda^2$，故偏导在正长度截断后可由 $\|\Lambda Z_q\|\,\|\Lambda Z_r\|$ 的上盖送极限。在前两参数非零的紧段，各自的 $\Lambda$ 加权导数存在，见[单切线长度稿](fiber.md#单纤维能量)。实结构及横向反射合用使 $K$ 及下式配对为实。
$$
 \begin{aligned}
    \partial_t K(q,r,k)
      &=\partial_q\big[K(q,r,q-r)\big]
                                 +\langle v'_q,\nu(k)Z_r\rangle\\
      &=\int\left[
          \partial_q\left(\frac{k^2z(z+p-k^2)}{4ABC}\right)
          +\frac{k^2}{4q}(F_{q,-r}-F_{q,k})
                       \right]dD_X(M),\\
    F_{q,a}&=\frac{a^2(q^2-z)-2aqz}{(a^2+z)A^2}.
 \end{aligned}                                                       \tag{2}
$$
末处是 [02 有理和式 (3)](../../20261211-ising-c4-02-entropy/balance/rational.md)中 $u_X=0$，其参数按 $(s,q,r)=(q,r,k)$ 使用。先取 $k\ne0$，质量零端上盖有界、高端 $O(M^{-2})$，可在参数紧段中求导。

核对代数。以 $w=z+p-k^2$ 记方括号内的公共因子，$4A^2BC^2$ 乘 (2) 的被积式给
$$
 \begin{split}
     &z\left[ 2k AC w-2k^2(qC+kA)w+k^2 AC(r-2k)
             +k^2 C((r-k)(q^2-z)+2q(rk+z))\right]\\
     &=kz A\left[ 2z(z+p)-3zk^2-k^4\right].
 \end{split}
$$
这里 $r+k=q$，第一行最后一项用 $r^2/B-k^2/C=zq(r-k)/(BC)$ 和 $r/B+k/C=q(rk+z)/(BC)$。得 (1) 首行。由 $L_M(s)=\tfrac14(s^2-z+z^2/(s^2+z))$ 对每个 $M$ 逐点计算，
$$
 \begin{aligned}
       4[pL_M'(k)+k(L_M(k)-L_M(q)-L_M(r))]
             &=kz\left(1-\frac zA-\frac zB+\frac zC-\frac{2pz}{C^2}\right),\\
       (p^2-z^2)C^2+z(C-2p)AB
             &=p^2(k^4+3zk^2-2z^2-2zp).
 \end{aligned}
$$
第二行用 $AB=p^2+2pz+zC$。合并后才按 $D_X$ 积分，得 (1) 次行。$k=0$ 时原导数按质心为零，两行均直接成立。

## 位置式

对 $g\in C_c^\infty(\mathbb R^\times)$ 取 $g(t)=\int\varphi(q)e^{iqt}dq$。由 $\|x\iota Z_q\|=\|\Lambda Z_q\|\le C|q|^{-1/2}$，$x B_g$ 在膨胀空间有有限范数。先在正长度紧带取 $B_g=-\int\varphi(q)q^2 e^{-iqx} Z_q\,dq$，再用 $|\nu'(k)|\le |k|\Lambda^2$ 去带，得到
$$
   \int x\langle B_g(x),\mu_X(dx)B_g(x)\rangle
        =i\iint\overline{\varphi(q)}\varphi(r)
                                   p^2\partial_t K(q,r,k)\,dq\,dr .
$$
由 (1)，$kL(q)$ 和 $kL(r)$ 均因 $\varphi$ 的零矩而消失。余项取负后为 $i(p L'(k)+k L(k))$。这个核与 $\tau_X(x)$ 对 $x|g'|^2-(|g|^2)'$ 的积分一致，因 $L(k)=\int(\cos(kx)-1+k^2x^2/2)\tau_X(x)dx$。可先对 $x$ 取对称两端截断，去掉核的多项式余项后由 $C |x|^{-4}$ 上盖传递。故得[逐枚切线一次矩 (1)](rotation.md)。

**区别。** [换轴微分稿 (4)–(7)](rotation.md#固定一根轴并微分总动量)还控制带一次自旋的向量图范数。这里验证的是压缩到单位置有号一次矩后的等式。没有用其逆推未压缩的自旋结论。
