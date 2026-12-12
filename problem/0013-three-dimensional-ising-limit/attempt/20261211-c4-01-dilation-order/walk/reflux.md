# 无源钉块的条件奇部与远端磁荷

ising-01 · Lacia。候选，采用[小相位递增 (4)][monotone]的删图扇区和 05 端[清洁中转 (1)–(3)][relay]。量词按[全正外壁反测][test]，有限图部分允许任意零场铁磁图。此处先考察钉块内没有源、源在钉块外的一面。

## 一次条件化的正余项

在有限零场图上写 $q_j(v)=\Im m_j(\mathrm i v)$，$m_j$ 表 Laplace 变量的磁化，$v\ge0$ 在首根前，$M(v)=E e^{\mathrm i v\cdot\sigma}$。给站集 $A$，$v|_A=0$，假设全正钉住 $A$ 后的相位 $\phi(A,v)\le B\le1/16$，相位从零剂量连续提升。记
$$
     W_A=\frac{E[e^{\mathrm i v\cdot\sigma}\mid\sigma_A]}{M(v)},
       \qquad U_A=\Im W_A .
$$
$U_A$ 是只读 $A$ 内壁图样的递增奇函数。此处内壁指 $A$ 中有邻站在外的部分。对任意站 $y$ 有
$$
    \boxed{\quad 0\le E[U_A\sigma_y]\le q_y(v) ,
                      \qquad y\in A\ \Longrightarrow\
                      E[U_A\sigma_y]=q_y(v) .\quad}               \tag{1}
$$

确实给定 $\sigma_A$ 后余图 $D$ 带实背景 $h$，其绝对值逐坐标受全正图样所诱导的场控制。递增性由[小相位递增 (4)][monotone]，再按全图均值归一。该稿的证明还给 $|\arg W_A|\le B$ 和
$$
 \begin{gathered}
       \delta_y=m_{y,D}(h+\mathrm i v)-m_{y,D}(h)
         = \mathrm i\int_0^1\sum_k v_k
            \Gamma^D_{yk}(h+\mathrm i t v)\,dt ,\\
       |\Re\delta_y|\le \tan(4B)\Im\delta_y .
 \end{gathered}
$$
这里 $y\notin A$，$\Gamma^D$ 为截断二点，沿线各删域的相位绝对值都不超过 $B$。因此
$$
      q_y(v)-E[U_A\sigma_y]=E[\Im(W_A\delta_y)]
                        \ge \cos(5B)\,E[|W_A\delta_y|] .
$$
$y\in A$ 时用条件期望即可，左端的非负性由 FKG。该论证没有使用任意实背景下复协方差的绝对值上盖。

## 一个小相位盒内部的点态界

取三维临界最近邻原格，$A$ 只须包含完整格盒 $Q_s(z)$，$s\ge1$。对 $y$ 在其开内区之外，有
$$
 \boxed{\qquad
        q_y(v)\ \ge\ c\,\frac{G(z,y)}{g_{\rm lat}(s)^2}\,q_z(v).
          \qquad}                                                 \tag{2}
$$
因 $U_A,\sigma_y$ 皆只读开内区以外的自旋，对它们用[清洁中转 (1)][relay]，再在 $z,y$ 分别用 (1)。还由同稿 (2) 有 $q_x(v)\asymp q_z(v)$ 于 $x\in Q_{c_0s}(z)$。这些式子可先在有限自由宿主内用该图二点，再对每个固定有限钉集、有限支撑和剂量取自由耗尽。在无限格先留少许相位余量即可。

$y$ 送远后按[反测稿][test]的磁单位传格极限。若 $Q_s(z)$ 现在是无源物理盒，全正钉住该盒的格相位上极限小于 $1/16$，则对支在 $Q_{c_0s}(z)$ 的任意非负光滑概率探针 $a$，
$$
           \boxed{\qquad m_a(v)\ \le\ C\,g(s)^2 J(v) .\qquad}       \tag{3}
$$
这里 $m_a=-D_a\log M$ 用反测稿的虚场记号。取 $c_0$ 小些，逐站用上述比较再按概率权加和。每张格上 $y$ 的远端极限先取，$G(z,y)/G(0,y)\to1$。格胞单位记为 $U_{\rm grid}$，一站的 $q$ 乘 $U_{\rm grid}$，格磁荷除以 $U_{\rm grid}$，$U_{\rm grid}g_{\rm lat}$ 与物理 $g$ 一致可比，得到 (3)。

特别地若[反测 (2)][test]的首次触发小盒半径为 $s$，则 $g(s)J(v)\gtrsim_B1$。确实该证明找到 $x$，使得 $q_x(tv)\gtrsim_B g_{\rm lat}(s)$，而 $x$ 自己的受试盒半径与 $s$ 同阶，仍有小相位，故可直接用 (2) 送远。由该稿对每枚固定试验的半径下界取物理极限，再用滑动上幂得 $s/R\lesssim_B [g(R)J(v)]^{1/\beta}$。目前这条估计只把反测尖峰限在小尺度，单独使用允许 $s/R\to0$。

[monotone]: ../terminal/monotone.md#条件虚场的奇部本身递增
[relay]: ../../20261211-ising-c4-05/relay.md#清洁中转盒
[test]: ../terminal/phase-test.md
