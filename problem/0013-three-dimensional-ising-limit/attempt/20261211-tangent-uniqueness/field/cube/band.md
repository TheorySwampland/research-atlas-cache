# 固定法向一端后的低频费用

沿用[任意阶前缀稿](order-loss.md)、[有界势稿](odd-dose.md)及[几何速度正测度](high.md)的候选输入，特别用 10 端[端点上盖 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/marginal.md)。固定实际切线及任意正单位，$f$ 是非负光滑紧支面源。取
$$
   \begin{aligned}
       T_n(f)&=\sum_{j=0}^{n-1}\frac{(-1)^j}{j!}
              \left(\frac d{dv}\right)^j\bigg|_{v=1}
                              \frac{q(\sqrt v f)}{\sqrt v},\\
       B_n(f)&=\partial_s|_0 T_n(f_s),\qquad
       H_{2n+1}(f)=T_n(f)-DT_n(f)[f].
   \end{aligned}
$$
$f_s$ 表在平面内以 $e^s$ 保质量放大，$B_1=B$。取小固定 $\delta>0$，写
$$
      W=\{U_f<\delta\},\qquad
        h=f\mathbf1_W,\qquad b=f-h,\qquad
        M_n=\int h V_h^n ,
$$
其中 $U_f$ 使用各盘的真实磁荷，$V_h$ 为原始三点直径势，见[分配稿](supply.md)。

## 低频上盖

有一份有限正测度 $\beta(dx\,d\lambda)$，$x$ 是第一枚法向标，$\lambda\in[0,\infty)$。对任意 $s>0$ 和 Borel 集 $E$，
$$
 \begin{aligned}
     \int_{x\in E} e^{-s^2\lambda}\,d\beta
          &=s^{-3}\,\beta_{s f}(E\times\mathbb R^2),\\
      B_n(f)&=\frac1{(n-1)!}\int e^{-\lambda}\lambda^{n-1}d\beta,\\
     \boxed{\quad
       \beta(E\times[0,u])\le C u\,q(f\mathbf1_E)
                         \le C u\int_E f\qquad(0<u\le1).
        \quad}                                                      \tag{1}
 \end{aligned}
$$
前两行用[三标正测度的构造](order-loss.md#限制三枚标记的低频费用)，只留第一枚法向标，及[逐阶稿 (2)](../wedge/hierarchy.md)。$\beta_{s f}$ 是[几何速度的两点测度](high.md)，与 $\beta(dx\,d\lambda)$ 的第二坐标含义不同。取 $s=u^{-1/2}$，则低频质量至多是首式右端的 $e$ 倍，按端点上盖至多 $C s^{-3}q(s f\mathbf1_E)$，再用 $s\ge1$ 和正射线凹性，得 (1)。

## 弱点处的端点下盖

若 $\delta$ 固定充分小，则有
$$
       \boxed{\quad
       \int e^{-\lambda}\beta(dx\,d\lambda)
                         \ \ge\ c h(x)V_h(x)\,d^2x .
          \quad}                                                    \tag{2}
$$
左侧对 $\lambda$ 作积分。关键是可固定 $x$，只把另外两点移进同一小盒。

确实按[瘦三角上几乎没有余图磁腿 (3)](odd-dose.md#瘦三角上几乎没有余图磁腿)，对 $|y-z|\le\tau|y-x|$，其中 $\tau$ 取固定充分小，零场三标 $P_{xyz}(0)$ 至少为 $cK(|x-y|)$。这里两枚法向标是 $x,y$，用的是 $y$ 接近普通标 $z$ 的情形。由[三标损失 (2)](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md#三标权)，三点均在 $W$ 时 $P_{xyz}(f)$ 仍有该下盖，先取 $\tau$ 再取 $\delta$。这一步的正测度构造只需在 $s=1$ 同时保留三标比较。第一行以 $\beta_f$ 读出，无需唯一确定每个 $s$ 的三标分解。

固定 $x$，把 $r\le |y-x|<2r$ 的各二幂环带切成固定个直径小于 $\tau r$ 的小片，写 $m_r$ 为 $h$ 在该环带的质量。限制 $y,z$ 同在一片，平方质量之和至少为 $c_\tau m_r^2$。因此左侧密度至少为 $c h(x)\sum_r K(r)m_r^2$。而
$$
     V_h(x)\asymp \sum_r K(r)h(B(x,r))^2
                          \asymp \sum_r K(r)m_r^2 ,
$$
末步对 $g(r)h(B(x,r))$ 作几何卷积的二次范数比较，使用滑动幂。得 (2)。

## 任意固定阶

存在模型常数 $C\ge1$，对所有整数 $n\ge1$，
$$
          \boxed{\qquad M_n\le C^n(n-1)!\,B_n(f).\qquad}           \tag{3}
$$
由 (1)，对第一坐标按 $f(x)\,d^2x$ 解体后，条件测度在 $[0,u]$ 的质量至多 $C_0 u$。可先对有理 $u$ 同时取上盖，再由右连续延拓，条件测度不要求为概率。位置边际的绝对连续性用[三标零场上盖](order-loss.md#限制三枚标记的低频费用)。在 $W$ 上，$s_f\ge1/2$，所以任一限制 $h_E$ 满足 $q(h_E)\ge |h_E|/2$，得 $V_h\le C_1 U_f$ 于 $h$ 几乎处处。取固定小 $\epsilon>0$，使 $\epsilon V_h\le1$ 且 $C_0\epsilon\le c/2$。由 (2)，在 $W$ 上仅保留 $\lambda\ge\epsilon V_h(x)$ 后，条件测度的 $e^{-\lambda}$ 积分仍至少为 $cV_h(x)/2$。在 (1) 第二行用此部分即得 (3)。

早先[势分档 (5)–(6)](order-loss.md#弱部按势分档)对固定阶给前缀积分比较，(2) 改为逐点及逐剂量。下一步在[深屏端点](deep.md)处理 $b$。
