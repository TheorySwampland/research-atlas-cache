# 格对合临界维数的下一位

本次推导。令 $V=V_L$ 为正定偶幺模格的全纯 VOA，秩 $24n$。设 $g$ 为型零的对合，保持 Heisenberg 空间，底层格等距仍记作 $g$。置
\[
 F=L^g,\quad r=\operatorname{rk}F,\quad \det F=2^a,\quad
 z=r-a,\quad d=(24n-r-a)/2 .
\]
于是 $2F^*\subset F$，$z$ 是 $F$ 的 Gram 矩阵模二的秩，$2^d$ 是扭模的有限群部分维数。记 $Y_g$ 为规范二阶 orbifold，$m(g)$ 为 $g$ 在 $V_n$ 中的负特征重数，$Z_V=P_L(j)$。

**定理。** 总有 $4\mid m(g)$。若 $z>0$，则
\[
 24\mid D(Y_g),\qquad 8\mid m(g).
 \tag{1}
\]
若 $d\ge4$，则
\[
 2m(g)\equiv P_L(0)\pmod{16}.\tag{2}
\]
特别地，若在同一个格对合上 $z>0$ 且 $d\ge4$，则 $48\mid P_L(0)$。这些式子对任意 $n$ 成立。

## 具有奇配对的固定格

由[临界扭迹公式](critical-sign.md)和[二阶格计算](klein-projection.md#排除奇数)，
\[
 24\mid D(V),\qquad
 D(Y_g)\equiv2D(V)-3m(g)\pmod {24},\qquad
 8\mid\operatorname{Tr}_{V_n}g=D(V)-2m(g).
\]
这给 $4\mid m(g)$ 及 $12\mid D(Y_g)$。若 $z>0$，取 $u,v\in F$ 满足 $(u,v)$ 奇。$g$ 在格态 $e^w$，$w\in F$，上按符号 $\chi(w)$ 作用。用 $u+v$ 替代 $u$ 之类的换基可保证 $\chi(u)=1$。

在 $Y_g$ 上仍有 $u,v$ 的 Heisenberg 电流。用极化的[电流迹公式](index.md)得
\[
 (u,v)\,\mathrm{CT}(E_2 Z_{Y_g})=
       12\operatorname{Tr}_{(Y_g)_n}u_0v_0.\tag{3}
\]
未扭部分的迹为偶整数，因为整电荷在对称不变型下成相反对。对扭模整权部分，$u_0$ 的电荷为整数，$v_0$ 的电荷在 $\frac12\mathbb Z$。这由[移位格扭模的动量陪集，§2.2](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf)得到，或直接由固定子格 $\ker\chi$ 的整电荷得到。各联合电荷空间又为 $2^d$ 的倍数，因为[负号扭模的有限群代数](klein-projection.md#混合迹的二进因子)与固定电流交换。相反电荷仍然等重，这是由于两个求和项作为 $V^g$ 模各自自对偶，其不变型都非退化。因此当 $d\ge1$ 时，每一对对迹的贡献都被二整除。结论 (1) 从 (3) 立即得到。

若 $d=0$，需要让两个电荷都整。写 $F_0=\ker\chi$。若 $z\ge4$，余维至多一的子空间 $F_0/2F$ 上的极化秩至少二，可直接选 $u,v\in F_0$。余下 $z=2$ 的情形有 $a=12n-1$ 为奇数。$F/2F$ 上配对的根基为 $2F^*/2F$，而
\[
 \chi(w)=(-1)^{(w,w)/2}\qquad(w\in 2F^*).
\]
事实上 $w=(1+g)x$，取 $e^x$ 和 $g(e^x)$ 的格群代数乘积，交换两项给出 $(-1)^{(x,gx)}$。在根基上，$(w,w')/2\bmod2$ 给出非退化对称配对，因 $(w,2F^*)\subset4\mathbb Z$ 迫使 $w\in2F$。该空间维数为奇数 $a$，配对不可能交替。因此 $\chi$ 在根基上非平凡，可给原来的两个向量各加一个根基向量，把符号都调成正，奇配对不变。此时用相反电荷等重即可完成 (1)。

## 扭模重数与尖点

仍记 $x=(\eta(\tau)/\eta(2\tau))^{24}$。如[尖点比较](critical-sign.md#常数项比较)，写
\[
 Q=Z(1,g)=A(x)+\sum_{j>0} b_j 2^{12j} x^{-j},\qquad
 A\in\mathbb Z[x],\quad b_j\in\mathbb Z.
\]
因为 $Q|S$ 的全部系数都被 $2^d$ 整除，先减去极部再取常数项，得 $2^d\mid A(0)$。又 $x\equiv j(\tau)\bmod16$，这是 $j=(x+256)^3/x^2$ 的直接推论。故
\[
 2m(g)=\mathrm{CT}(Z_V-Q)
  \equiv\mathrm{CT}\big(P_L(j)-A(j)\big)
  \equiv P_L(0)-A(0)\pmod{16} .\tag{4}
\]
最后一步因为 $P_L(j)\equiv A(j)\bmod2$，由首项逐次比较知多项式各系数同余，正次幂的常数项又是 $24$ 的倍数。$d\ge4$ 给出 (2)。若 $z=0$，则 $F=\sqrt2 J$，$J$ 为整幺模格，$d=12n-r$。这时 $\chi$ 由上式唯一确定，$Q$ 的非振子部分就是 $\sum_{w\in J}(-1)^{w^2}q^{w^2}$。所以此分支的 $m(g)$ 模八与提升选择无关。结合 (1)，所有分支的 $m(g)$ 模八都与型零提升选择无关。

## Klein 四群

用[临界投影的记号](klein-projection.md)，对二维初等阿贝尔群的横截全纯扩张 $X$ 记 $c$ 为任一混合迹 $c_g$，各项模八相同。则
\[
 \boxed{\ 4\mid D(X)\quad\Longleftrightarrow\quad
          c\equiv\sum_{g\ne1}m(g)\pmod8.\ }\tag{5}
\]
事实上 $4D(X)\equiv D(V)+3\sum_g(D(V)-2m(g))+6c\bmod16$，而 $24\mid D(V)$，$10D(V)$ 已是十六的倍数。

若有一个 $d_g\ge5$，则混合项消失模八。若此时另有某个 $z_h>0,d_h\ge4$，则 (1)、(2) 使所有 $z>0$ 或 $d\ge4$ 的元素都无贡献。只有 $z=0,d\le3$ 的元素尚须另外分析。若无此 $h$，且每个 $z=0$ 的元素都有 $d\ge4$，则只剩检查 $P_L(0)$ 能否被十六整除，或 $z=0$ 的元素数是否为偶。此处给出判据，并未排除这些剩余情况。
