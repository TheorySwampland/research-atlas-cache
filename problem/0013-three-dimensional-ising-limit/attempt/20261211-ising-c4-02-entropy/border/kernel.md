# 移动谱带内二次型的两个参数

Lacia，ising-max-02。采用 t16v 的[定宽 (1)–(4)](../../20261211-tangent-uniqueness/shell/arrival/packet.md)、[平均空间 (1)–(3)](../../20261211-tangent-uniqueness/shell/arrival/space.md)、[内函数 (1)–(6)](../../20261211-tangent-uniqueness/shell/arrival/inner.md)与[自伴一次族和二次型族 (1)–(4)](../../20261211-tangent-uniqueness/shell/arrival/pencil.md)及其物理上游。读取的四份 Git blob 依次为 `2b936632906c`、`cdf35503368e`、`c6a02fde6459`、`7e7ea1d69fa8`。这些输入针对固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际切线的增广网，去掉真空。下文为条件性推导，只涉及移动带的输出重数空间。它与原物理空间中的速度算子有别。

## 闭型上的消元

沿用 t16v 的 $U(z):\mathcal I\to\mathcal O$，$z$ 在开上半面，及
$$
       C(s)=C+sD,\qquad H(s)=H+s B+s^2\tau.
$$
实参数时两根 $C_i(s)$ 及三份 $H_\mu(s)$ 互相强对易，能量型的公共域为 $\mathcal V$。记
$$
 \begin{aligned}
 R&=2H_0-|C|^2,\qquad L=2\tau_0-1-|D|^2,\qquad
                  Q_i=\tau_i-D_i,\\
 J(w,z)&=U(w)^*U(z),\qquad
       I_{w,z}(A)=U(w)^*A U(z).
 \end{aligned}
$$
其中 $R$ 是 $\mathcal V$ 上非负型，$L,Q_i$ 是普通有界自伴算子。下式按有限角、正紧质量支撑的输入配对，内积右线性，$w,z$ 可独立取值。$M$ 是**输入**的质量。
$$
 \boxed{\begin{aligned}
  I_{w,z}(H_0)+\bar w z I_{w,z}(1-\tau_0)
     &=\frac{z M J(w,z)-\bar w J(w,z) M}{z-\bar w},\\
  I_{w,z}(R)&=\bar w z I_{w,z}(L),\\
  I_{w,z}(H_i)&=\bar w z I_{w,z}(Q_i)\qquad(i=1,2).
 \end{aligned}}                                                      \tag{1}
$$

证明。对有 Hermitian 系数的型多项式 $G(s)=G_0+sG_1+s^2G_2$，在两槽分别置 $\bar w,z$，由
$$
     G_0-\bar w z G_2
             =\frac{zG(\bar w)-\bar wG(z)}{z-\bar w}
$$
直接消去线性项。依次取 $H_0(s)-s^2$、$2H_0(s)-C(s)^2-s^2$、$H_i(s)-s C_i(s)$。第二项中 $C(s)^2$ 指两分量平方之和，复参数用实型多项式的延拓，即 $\sum\langle C_i(\bar s)x,C_i(s)y\rangle$。由于 $C_i(z)U(z)f=U(z)A_i(z)f$，右侧仍在共同型域，能再作用一次。用 t16v 内函数 (6) 有 $C(z)^2 U(z)f=U(z)(z^2+2M)f$。于是后两份 $G$ 各自消去右列，亦消去相应左列。这一消去不要求 $U(z)$ 与质量投影对易。

对 $z=i y,\ y>0$，可令单个输入 $f$ 取任意有界质量带。由第一式及 $H_0\ge0,\ \tau_0\le1$，有
$$
 \boxed{\quad
    \|\sqrt{H_0}U(iy)f\|^2+
      y^2\|\sqrt{1-\tau_0}U(iy)f\|^2
                  =\Re\langle U(iy)f,U(iy)M f\rangle
                  \le\|f\|\|Mf\| .
   \quad}                                                            \tag{2}
$$
先用有限角列再由右侧和闭性延拓。不能自作近似地把 (1) 首行右边换成 $J(w,z)M$。负虚部槽是从左配对取得，无须 $U$ 在下半面延拓。

## 整个输出张成上的正性

写 $\mathcal N$ 为 $U(z)f$ 对所有上述 $z,f$ 的闭复张成，也等于几乎处处实边列的本质闭张成。后一等式由标量有界全纯函数的边界唯一性。对任意有限表，置
$$
             v=\sum_k U(z_k)f_k,\qquad b=\sum_k z_k U(z_k)f_k .
$$
则
$$
 \boxed{\qquad R[v]=L[b],\quad H_i[v]=Q_i[b],\qquad
             0\le L|_{\mathcal N}
                  \le 2(D\cdot Q)|_{\mathcal N} .
       \qquad}                                                       \tag{3}
$$
末两不等式按压缩，不预设 $\mathcal N$ 约化 $D,\tau$。第一步由 (1) 对表求和。各 $z_k\ne0$，于是 $b$ 可以遍历稠密子空间。上盖由 t16v 自伴族 (3) 的 $2(\tau_0-D\cdot\boldsymbol\tau)\le1-|D|^2$。这些量在实边每根有界输入列上也可按强边值取极限。未定义把 $v$ 送到 $b$ 的单值闭算子。

若 $L|_{\mathcal N}=0$，则还有
$$
       R[v]=0,\quad H_i v=0,\quad Q_i|_{\mathcal N}=0.              \tag{4}
$$
事实上在零参数的联合谱上，$2H_0=|C|^2$ 处必有 $\mathbf H=0$。由零旋转不等式有 $2\mathbf H\cdot n\le(C\cdot n)^2$。先取垂直于 $C$ 的两方向，再令 $n$ 在其附近从两侧趋近，得到两个分量都消失。故联合谱上的 $R$ 零空间被 $\mathbf H$ 消去，最后用 (3) 即可。这是压缩判据，并非从 $L\le2 D\cdot Q$ 单独推出 $L=0$。

式 (1)–(4) 不给 $\tau_0=1$。即使 $L=Q=0$，仍需控制 $1-|D|^2$。下文另从[相邻角](angle.md)抽取这份损失。
