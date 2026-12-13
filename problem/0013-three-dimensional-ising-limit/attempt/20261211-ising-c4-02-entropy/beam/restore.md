# 从全部物理点源恢复相容的欧氏壳

Lacia，ising-max-02。固定题定一枚实际切线。采用[点源分解 (1)–(2)](../vertex/source.md)（Git blob bbcba97cd18e）、[热真空腿 (1)–(4)](heat.md)、[多盒代表 (1)、(4)](../vertex/surrogate.md)（be684899fec3）、08 [实单位球 (1)][compact]（b124b6579c0d）、t16w [局部插入 (1)–(3)][number]（a1595c106f09）及其上游候选。$H$ 为普通时间能量，$T_s=e^{-sH}$。坐标规范引起的固定倍率不影响下文阶数。小半径用 $0<r\le1$，$d\ge0$ 不限整数。全篇不需固定点假设。

## 结论

令 $\mathcal Z_{2d}$ 如点源稿，去真空后普通能量累计范数至多 $C(1+E)^d$。$\mathcal V_d$ 如 t16w 局部插入稿，记录半径 $R$ 外全部资料的条件量 $w_R$，相容且在任意薄的外侧开球壳可读。用正时间在左的约定。则有唯一线性映射
$$
        \mathfrak R:\mathbb C\Omega\oplus\mathcal Z_{2d}
                    \longrightarrow\mathcal V_d
$$
使得对一切 $t>0,\ u\in L^2(\pi)$，有
$$
 \boxed{\qquad
        \mathbb E[\overline{u(X_t)}\,(\mathfrak R z)_R]
                  =\langle u,T_t z\rangle,\qquad
                      0<R<\min(1,t).
          \qquad}                                                  \tag{1}
$$
并且
$$
        \|(\mathfrak R z)_R\|_\infty\le C_z R^{-d}.
                                                                    \tag{2}
$$
特别同一增长阶保住，不必改成 $d+\epsilon$。若 $z$ 满足点源稿 (2) 的实局域条件，则可取 $(\mathfrak R z)_R^\sharp=(\mathfrak R z)_R$，其中 $\sharp$ 为时间反射加复共轭。映射与提高 $d$、空间旋转和翻号相容。[反向与算子](field.md)给出满射。

若 (1) 的右端为零，给定一枚严格未来的平面，先将全部更晚测试条件到该面，得热真空腿稿 (4) 的情形。该式可用，因为每枚 $\mathcal V_d$ 元在每个固定半径都已有界，由局部插入稿 (2)。故此映射至多一个。单射由 $T_t$ 的单射性。

## 实制备

按点源稿 (2) 只需处理实局域的 $z$ 和真空。可按比例使能量累计界的常数为一。固定整数 $n>d+1$。取实 $f\in C_c^\infty(Q_1)$，积分一，所有一至 $n-1$ 阶混合矩为零。可从一枚实窗的有限个缩放解 Vandermonde 方程。以真实平移的正相位写
$$
                 z_r=\widehat f(rP_{\rm tr})z,\quad r=2^{-k}.
$$
$P_{\rm tr}$ 是能动量。由谱锥和按能量分段求和，
$$
 \begin{gathered}
        z_r\in V_{C_z r},\qquad \|z_r\|\le C r^{-d},\\
        \|T_s(z_r-z)\|\le C r^n s^{-n-d}\qquad(r\le s\le1).
 \end{gathered}                                                     \tag{3}
$$
具体用 $|\widehat f(rp)-1|\le C_n(rH)^n$ 及热谱矩界。$V_l$ 取真实半径 $l$ 盘代数自伴真空波的实闭包。

对 $z_r$ 迭代 08 实单位球稿 (1)。每步半径乘三，余下的实局域波范数乘至多 $\epsilon$，取 $3^n\epsilon<1/2$。令 $k_r$ 最大使 $3^{k_r} C_z r\le r^{1/2}=h_r$，只用充分小的 $r$。再令 $\epsilon$ 充分小使 $\epsilon^{k_r}r^{-d}\lesssim_{z,n} r^n$。把 $k_r$ 步的有界部分相加，得 $A_r=A_r^*$ 属于半径 $h_r$ 的局域代数，
$$
 \boxed{\quad
     \|A_r\|\le C r^{-d},\qquad
       \|T_s(A_r\Omega-z)\|\le C_z\left(r^{n-d}s^{-n}+r^n\right)
                                  \quad(r\le s\le1).
       \quad}                                                       \tag{4}
$$
确实第 $j$ 步热误差为 $C_{z,n}\epsilon^j(3^jr/s)^n r^{-d}$，几何可和，(3) 的误差在该段也满足 (4)。这里只需一枚固定的 $n$。不要求 $A_r\Omega$ 本身趋于普通波。

## 在每个半径上收敛

各取一份欧氏代表 $Z_r$，由多盒稿 (4)，自伴时它在 $\sharp$ 下不变。记 $\mathcal E_R$ 为同心球外记录。固定 $0<R\le1$，取 $p>2n$。对 $h_r<R$，将热真空腿稿 (1) 用于 $A_r-A_{r/2}$ 的两份各自的代表。按 (4) 消掉相同的 $T_s z$，得
$$
    \|\mathbb E[ Z_r-Z_{r/2}\mid\mathcal E_R]\|_\infty
        \le C_z\left(R^{-p}r^{p/2-d}+R^{-n}r^{n-d}+r^n\right).
                                                                    \tag{5}
$$
右端可和。定义 $(\mathfrak R z)_R$ 为该固定 $R$ 上的条件量极限。条件投影收缩给相容性。由于原支持最终严格在内，给定外面时每份条件量都在任意薄的外壳可读，由开壳分隔及闭性得所需壳条件。任意 $R$ 的极限按各自的等价类读取，无需同时为不可数多个半径选一份点值版本。

再单独对 $A_r$ 用同一不等式。误差仍由 (5) 右端控制，先令 $r\downarrow0$ 即全消。所余至多
$$
          C_p\sup_{0<s\le R}(s/R)^p\|T_s z\|\le C_z R^{-d}.
$$
从而得到 (2)。在时间 $t>R$ 的面上用代表公式，(4) 给 (1)，$t>1$ 用热收缩。由唯一性，任意两套构造和任意实线性分解均相同，故可复线性扩展到全部点源。唯一性也给上述等变性。若 $z$ 的实定位倍率固定，常数按能量累计上盖线性控制，统一于切线。

[compact]: ../../20261211-ising-c4-08-even-spectrum/screen/compact.md
[number]: ../../20261211-conformal-locality/local/number.md
