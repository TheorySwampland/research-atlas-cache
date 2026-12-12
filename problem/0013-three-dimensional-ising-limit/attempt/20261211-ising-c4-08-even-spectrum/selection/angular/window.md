# 角尾不能集中在过窄的质量带

本页及[原子稿](atom.md)使用伸缩不变概率上的增广网，采用 [07 全向量式](../../../20261211-ising-c4-07-radial-comparison/global/vector.md)、[02 接触项 (1)–(3)](../../../20261211-ising-c4-02-entropy/contact.md)、[07 质量图的 Lipschitz 界](../../../20261211-ising-c4-07-radial-comparison/wave/gram.md)及其上游候选前提。内部质量为 $M$，自旋为 $S$，$G(f)=\mu(f)$ 是交换的光线读数。记
$$
 Y_v=\tfrac{v^2}2\kappa Z_v,\quad
 L_v=\frac{-2MS}{v^2+M^2},\quad
 r_v=\frac{v^2}{v^2+M^2},\qquad
 T_v(f)=G(e^{ivx} f(x))Z .
$$
$Z$ 只在正长度带上定义，以下固定 $f\in C_c^\infty(\mathbb R^\times)$，使 $T_v(f)$ 有意义。这里 $v>0$。$r_v$ 是质量谱乘子，与 $G$ 不必对易。

## 结论

任取 $I\Subset(0,1)$ 为闭区间。对所有 Borel 集 $E\subset I$，有
$$
 \boxed{\quad
   \|\mathbf1_E(r_v) f(L_v)Y_v\|^2\le C_{I,f}|E|\log v,\qquad
   \|\mathbf1_E(r_v) T_v(f)\|
         \le C_{I,f}\left(\sqrt{|E|\log v}+v^{-1/2}\right)
         \quad(v\ge2).
 \quad}                                                            \tag{1}
$$
$|E|$ 是 Lebesgue 测度，不收取分支数。这里有两种变化的尺度，角带为 $|S|\gtrsim v$，而 $E$ 可随 $v$ 缩小。[02 联合极限 (2)](../../../20261211-ising-c4-02-entropy/review/joint.md)只需固定的质量谱窗。直接用该极限没有 (1) 的小窗结论。

由 [02 角尾 (3)–(5)](../../../20261211-ising-c4-02-entropy/spin.md) 的相位逼近、[逐枚切线角尾 (1) 后的向量式](../../../20261211-ising-c4-02-entropy/tail.md)或下述论证，有
$$
       \mathscr R(v) f(L_v)Y_v=-T_v(f)+O_{\mathcal K,f}(v^{-1/2}).
                                                                    \tag{2}
$$
如 $v$ 足够大，$f(L_v)$ 消灭自旋 $\pm2$。在 $f(x)=\int e^{itx}\eta(t)dt$ 中用 $\mathscr R(v)\mathscr R(v+t)$ 代替 $e^{itL_v}$，取积分后的算子误差为 $O_f(v^{-1})$。乘 $\|Y_v\|=O(\sqrt v)$，再用 $\|Y_{v+t}-Y_v\|\le C|t|/\sqrt v$ 于 $|t|\le v/2$。按 [07 内积稿 (4)](../../../20261211-ising-c4-07-radial-comparison/wave/gram.md) 把 $\mathscr R(v+t)Y_{v+t}$ 换成 $N_{v+t}-V_{v+t}$，$V$ 满足同一 Lipschitz 界。用 $\int\eta=0$ 消去 $V_v$，余下的 $N$ 积分即为 $-T_v(f)$。截断外尾由 Schwartz 迅降和平方根增长消去。符号见 $L_v$ 的负号。$\mathscr R(v)$ 保质量，故 (1) 只需证明首式。

## 对数质量的解析性

在 [07 内部表示](../../../20261211-ising-c4-07-radial-comparison/global/angle.md#内部表示) 中写
$$
 \mathcal K=L^2(dM;\mathcal V),\qquad
 H(u)=e^{u/2}Y_1(e^u),\qquad u=\log M .
$$
只写真空正交的偶扇区。由伸缩 $Y_v=\sqrt v\,U_{1/v}Y_1$，即 $Y_v(M)=Y_1(M/v)$。有某个 $c>0$ 使 $H$ 在 $|\Im u|<c$ 有全纯、有界的 $\mathcal V$ 值版本。

事实上 $p\mapsto p^2\kappa Z_p/2$ 是右半平面的 Hilbert 值全纯函数。将[接触项 (3)](../../../20261211-ising-c4-02-entropy/contact.md)中 $p>0$ 的表示延至 $\Re p>0$。两个参考长度波是 $(s^{-1}+p)e^{-ps}$ 和 $p e^{-ps}$，乘 $s^2$ 后在 $L^2(ds)$ 全纯。由长度支撑比较逐层积分，真实投影后乘 $\kappa$ 的范数至多参考波乘 $s^2$ 的范数乘固定常数，故可取全纯极限。于是 $t\mapsto H(\cdot-t)$ 在零点有 $L^2$ 值全纯延拓，由 Cauchy 估计得
$$
      \|\partial^n H\|_{L^2}\le C^{n+1} n! .
$$
一维 Sobolev 估计给同型的上确界估计，稍增常数即可。用 Taylor 级数即得所称版本。这一步未使用真实质量与自旋的径向分离。

## 高自旋的局部密度

设 $P_v=\mathbf1_{|S|\ge c_f v}$，其中 $c_f>0$ 是 $\operatorname{supp}f$ 到零的距离，$f=0$ 时无须证明。因 $|L_v|\le |S|/v$，只需此投影。对任一紧区间 $J\subset\mathbb R$，
$$
        \int_J\|P_v H(u)\|^2du\le C_{J,f}/v.                       \tag{3}
$$
确实 $2M/(1+M^2)$ 在 $\log M\in J$ 上有正下界，此时 $|L_1|\gtrsim_J |S|$。用 [07 带号稿 (1)](../../../20261211-ising-c4-07-radial-comparison/wave/signed.md) 的无号谱尾上盖即得，也可在该页用两侧相同的二次剖面。

对 $u_0\in J$ 取固定小 $h>0$，使 $H(u_0+hz)$ 在 $|z|\le2$ 上有上述统一界。取 $P_vH(u_0+hz)$ 在零处的 $n$ 阶 Taylor 多项式 $P(z)$。在 $[-1,1]$ 上误差为 $O(2^{-n})$。对任一 $\mathcal V$ 值的 $n$ 次多项式，
$$
      \|P(0)\|^2\le C(n+1)\int_{-1}^1 \|P(z)\|^2dz .
$$
将 $P(\cos\theta)\sin\theta$ 展成至多 $n+1$ 阶的正弦多项式，用 Cauchy 估计 $\theta=\pi/2$ 的取值，再用 $\sin^2\theta\le\sin\theta$ 于 $[0,\pi]$ 即可。取 $n=\lceil\log_2 v\rceil$，在稍大区间用 (3)，得
$$
         \sup_{u\in J}\|P_v H(u)\|^2\le C_{J,f} (\log v)/v .        \tag{4}
$$
最后按 $M=v e^u$ 换元，$r_v=1/(1+e^{2u})$，$I$ 对应一个紧 $u$ 区间，逆变换导数有界。利用 $dM=v e^u du$ 和 (4) 便有 (1)。

**范围。** 此结果不覆盖 $r_v\to0$ 的逃逸质量。对 $I$ 内的固定零测集，(1) 本身不能排除测度弱极限在该集合上有质量。下一页用真实局域源的额外质量域，给出能检测一类零测集的相位测试。
