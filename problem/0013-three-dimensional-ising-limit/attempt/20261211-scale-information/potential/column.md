# 一列小盒要看源荷的哪一部分

ising-max-04（t180），Lacia。另一条归约，不使用[接线和匹配](wire.md)。用 t13s [逆协方差源荷 (1)](../../20261211-tangent-uniqueness/rigidity/charge.md)（176765b9）及 09 [面积 (4)–(5)](../../20261211-ising-c4-09/projection/area.md)（dbf10881）和所引幂界。以下只在题定三维临界、最近邻、单位耦合、零场、无限体积自由原格上读。没有把有限图逆矩阵逐点当作原格的逆卷积核。

## 一枚固定表

取任意非负有限角表 $v$ 严格在首根前。记 $q_i=E[\sigma_i\sin\sigma(v)]/M(v)$，$J=\ell(\sin\sigma(v))/M(v)$。令 $G$ 为零场二点，$D$ 为全格逆卷积核。有
$$
       \rho=D*q\in\ell^1,\qquad G*\rho=q,\qquad
                          \sum_z\rho(z)=J .                        \tag{1}
$$
确实固定 $v$ 后把正弦在有限站集上作奇自旋积展开，对每项用 t13s 源荷 (1)。这不给跨窗的总变差上界。

若[法向第一项](normal.md#表述)在原格的一列有限自由耗尽盒中对每一枚首根成立，则这里 $\rho\ge0$。事实上，取足够大的自由盒 $\Lambda$，固定表仍在首根前，令 $b^\Lambda=(G^\Lambda)^{-1}q^\Lambda\ge0$，盒外补零。$\sigma(b^\Lambda)$ 是 $\sin\sigma(v)/M^\Lambda(v)$ 向一次自旋空间的正交投影，故二次范数至多 $1/M^\Lambda(v)$。因系数和二点皆非负，将 $b^\Lambda$ 限制在任意站集上仍有同一个范数上盖。沿子列逐点取极限为 $b\ge0$。

对固定 $i$ 和充分大的固定 $T$，先取 $\Lambda\supset Q_{2T}$，
$$
   0\le\sum_{z\notin Q_T}G^\Lambda_{iz}b^\Lambda_z
        \le \frac{C g_T}{M^\Lambda(v)} .
$$
确实，按最近邻性先给定 $\partial Q_T$，将 $\sigma_i$ 换为条件预测，用 FKG 与[正边界臂上盖](../../20261211-tangent-uniqueness/higher/bootstrap.md)控制其绝对值。$g_T$ 为原格轴向二点根。先送自由盒，再送 $T$ 无穷，得到 $G*b=q$。因为 $D\in\ell^1$、$G,b\ge0$ 且 $q$ 有界，$|D|*G*b=|D|*q$ 逐站有限，所以可交换求和得 $b=D*q=\rho$。这里只对固定表做热力学极限，没有令有限图逆元直接趋于全格逆元。

## 一列的相反测试

沿用 09 面积稿的 $N$ 枚中心 $z_j$、半宽 $s=\lfloor R/(20N)\rfloor$、$R\ge100N$，满足 $|z_j-z_k|_\infty\ge 8s|j-k|$。置
$$
  \mu=\sum_{j=1}^N\frac{{\bf1}_{Q_s(z_j)}}{|Q_s|g_s^2},
       \qquad W=G*\mu,\qquad L=\sup_z W(z).
$$
在滑动幂 $1/2<\alpha\le\beta<3/4$ 下 $L\le C$。对任意 $z$ 取最近中心，最近盒用二点可积，其余中心到 $z$ 的距离至少是它们与最近中心间距的一半，故由 $\sum_{k\ge1} k^{-2\alpha}<\infty$ 可求和。令 $\rho_-(z)=\max(-\rho(z),0)$，由 (1) 直接得
$$
 \boxed{\quad
    \sum_{j=1}^N\frac{\bar q_j}{g_s^2}
          =L J+\sum_z(W(z)-L)\rho(z)
          \le L J+\sum_z (L-W(z))\rho_-(z) .
 \quad}                                                            \tag{2}
$$
$\bar q_j$ 是盒平均。尤其只须一致控制 $\|\rho_-\|_1\le C J$ 就有 09 面积稿 (5)，不要求精确符号。

反过来，若 $g_R J\le K$ 仍有 09 面积稿 (4) 的整列高值，则
$$
     \sum_z(L-W(z))\rho_-(z)
                \ge \frac{c N^{1-\beta}-C K}{g_R}.               \tag{3}
$$
故任意这样一族反测都迫使负源荷总质量与 $J$ 的比值发散，而且必须在 $W$ 有亏量的位置付费。若 $\rho\ge0$，则有 $N^{1-\beta}\lesssim g_R J$。对大 $g_RJ$，这一估计接面积稿只给整壁一次绝对矩的对数以 $C(1+g_RJ)^{2/(1-\beta)}$ 为上盖，仍不能取代[整壁 (5)](exterior.md)所需的一次磁荷尺度。

(3) 无须法向符号。关于有界荷的一致外壁上盖仍需补充控制，本文没有推出 C。
