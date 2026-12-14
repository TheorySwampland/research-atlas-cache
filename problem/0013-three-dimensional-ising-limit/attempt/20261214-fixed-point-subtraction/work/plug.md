# 一张零平面上的整条弯缝可以在有宽度的区域里补齐

接[零向费用 (4)](pressure.md)、[扩张对偶 (1)](transport.md)、[等宽带 (2)](head.md)。这里不用在弯缝自身构造局域自由度。把所有不能直接按平面去缝的地方罩进一枚有界框，利用外环带的对偶和分裂，将可能遗漏的算子压到内框，再由一对剖面楔消去。

## 1　两张平行零面的外区

固定 $w>0$。在[剖面楔](pressure.md)的约定下，令
$$
 \begin{aligned}
 U_f&=W_f,\quad W_0=\{u<0,\ v>0\},\\
 V_h&=(w,-w,0)+j_W W_h,\qquad j_W(u,v,x)=(-u,-v,x),\\
 T(f,h)&=U_f^\perp\cap V_h^\perp .
 \end{aligned}
$$
平移按 $(u,v,x)$ 写，$\perp$ 表类空补的内部。$f,h$ 为非负紧支 Lipschitz 函数，故 $U_f\subset W_0$，$V_h\subset V_0$。上面写 $U,V,T$ 指开域，放入代数式时写 $\mathcal M$。有
$$
 \begin{aligned}
   \mathcal M(T(f,h))\vee\mathcal M(V_h)&=\mathcal M(U_f)',\\
   \mathcal M(T(f,h))\vee\mathcal M(U_f)&=\mathcal M(V_h)' .         \tag{1}
 \end{aligned}
$$
进一步，对每枚实际切线，除至多可数个 $w$ 外，同时对这些 $f,h$，
$$
 \boxed{\quad
       \mathcal M(T(f,h))'=\mathcal M(U_f)\vee\mathcal M(V_h).
       \quad}                                                       \tag{2}
$$
(1) 的证明本身不用除去 $w$。本页不假定一般有弯曲边界的管满足对偶。

## 2　局部补缝

先单看 $U_f$ 和 $U_f^\perp$，它们的代数互为交换子，见[剖面公式 (1)–(2)][profile]。两者是因子。事实上 $M_0$ 的中心与平直分界的两侧全部局部算子对易，由[平面补缝][slice]和全网不可约性，中心为标量。再作剖面酉共轭即可。

写 $D(B)$ 为零时面开片 $B$ 的开因果发展。取零面一枚有界开矩形 $K$，内部含有所有非平直缝的**整份因果投影**，即对每个 $x\in\operatorname{supp}f$，含闭盘
$$
    (x'-x)^2+(z'+f(x)/2)^2\le f(x)^2/4 .
$$
可以取 $K$ 的右侧 $z$ 上界为任意小的正常数。取更大的零面矩形 $\overline K\subset O$。若代数 $\mathcal N$ 包含
$$
      \mathcal M(D(O)\cap U_f),\qquad
      \mathcal M(D(O)\cap U_f^\perp),
$$
则对任意 $\overline K\subset O_1\Subset O$ 的略小开矩形，
$$
                       \mathcal M(D(O_1))\subset\mathcal N.         \tag{3}
$$
这里仍要求 $O_1$ 真正包含 $\overline K$。

证明如下。$O\setminus\bar K$ 在零时面上除 $z=0$ 线外都落在所给两侧之一，直接用[剖面开域][profile]的不等式即可。故按平面去缝，$\mathcal N$ 含整份 $M(O\setminus\bar K)$，$M$ 指零面网。取 $\overline K\subset K_1\Subset O_1$。由[有界片的加厚局部化 (2)][bounded]用于中间的平面矩形环带，
$$
    M(O_1)\cap M(K_1)'\subset M(O\setminus\bar K),\qquad
            \mathcal N'\subset M(O_1)'\vee M(K_1).                 \tag{4}
$$
确实左侧与环带 $O_1\setminus\overline{K_1}$ 的整个平面外部对易。由[有间隔的中间因子][split]，$M(O_1)'$ 和 $M(K_1)$ 的乘法给正规张量积。这个矩形版本也可按[去缝 (2)][slice]证明，用嵌套矩形代替三角形。

取 $\overline{K_1}\subset O_2\Subset O_1$，在 $M(O_2)$ 和 $M(O_1)$ 间插入 I 型因子 $B(H_a)\otimes1$。于是 $M(O_1)'\subset1\otimes B(H_b)$。对 $Z\in\mathcal N'$ 在 (4) 右侧按 $H_b$ 上任意正规泛函切片，得 $Y\in M(K_1)$。因为 $D(O_2)$ 内的两侧测试都在 $B(H_a)\otimes1$ 内，且都与 $Z$ 对易，它们也与 $Y$ 对易。

在普通空间中规定缝的点 $(x,z)=(x,-f(x)/2)$ 的时间为 $f(x)/2$，在 $K$ 以外规定时间为零。两份资料合起来的 Lipschitz 常数严格小于一。缝内用 $f$ 的 Lipschitz 界，跨到 $K$ 外用闭盘紧含及距离余量。可按同一常数延拓到全空间。所得图的非零部分在 $D(O_2)$ 内，因为时间绝对值至多为到 $K^c$ 距离的固定小于一倍。图上缝的两侧分别是 $U_f$ 和 $U_f^\perp$ 的 Cauchy 图。确实沿固定 $x$ 增大 $z$ 时 $u$ 严格增大，图点与每颗缝点严格类空，故分属两侧。经过其中一个开域内点的任何无尽因果线与图的交点一定在同一侧。反之若交点在另一侧，它们会有因果接触，违反两域类空分离，交点也不能在缝上。由[开域传播][slice]，两张开片内的局部测试分别生成两代数。

于是 $Y$ 和全部 $U_f,U_f^\perp$ 的代数对易。图在 $D(O_2)$ 里的部分用切片，其余在零面上且在 $\overline{K_1}$ 之外，用 $Y\in M(K_1)$ 的局域性。两代数互为交换子且为因子，故 $Y$ 为标量。切片任意，得 $Z\in M(O_1)'$，即 (3)。

## 3　接回一侧

由 (3) 可补 $U_f$ 的整条缝，且矩形 $O$ 可选在 $z<w$ 内。这时 $D(O)\subset V_0^\perp\subset V_h^\perp$。因此
$\mathcal N=\mathcal M(T(f,h))\vee\mathcal M(U_f)$ 满足 (3) 的包含要求。非平直部分以外的平直缝在局部用[平面去缝][slice]补齐。

给出共同的全图。对第二条缝作同一构造，时间反射并交换上下，闭盘都在 $z\ge w$。两边的框可在平面上留正间隔。把两张图中零面以外的部分放在相应框中，其余仍用零面。每张图在框外恒零，拼成的时间函数 Lipschitz 常数仍可取两者较大值，沿直线分段即见。两条缝之间的开片在 $T(f,h)$ 内，两侧开片在各自外楔内，按第 2 节图的判别即可。由 (3) 补齐第一条缝，故在第二条缝内侧的整张开片上，每点已有小菱形被 $\mathcal N$ 覆盖。用开域传播及第二条缝的 Cauchy 性得 (1) 第二行。第一行交换两侧。

## 4　传递对偶

在 (2) 对平直带成立的任一 $w$，即[等宽带 (2)](head.md)中半宽 $w/2$ 的非例外值，先由 $T(0,0)$ 扩张到 $T(f,0)$，再到 $T(f,h)$。两次所需的接回等式由 (1) 成立，局部费用由[零向变分 (4)](pressure.md)及反射有限。用[扩张对偶 (3)](transport.md)两次即得 (2)。这里的例外只随宽度及原切线，未要求剖面族可数。

**几何界限**　两份弯缝在本页各自有一枚平面框，框的因果发展与对面外楔不交。一般同向移动的长扫管还要处理没有这种共同平直外罩的情形。

[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[slice]: ../../20261211-ising-c4-02-entropy/seam/slice.md
[bounded]: ../../20261211-ising-c4-07-radial-comparison/cone/limit.md
[split]: ../../20261211-ising-kac-fold/modular/factor.md
