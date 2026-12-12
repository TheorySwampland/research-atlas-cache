# 局域正场测试与高动量下界

沿用[正场谱](spectrum.md)的齐次临界场 $h$、磁化 $m$、磁化率 $\chi$、半径 $R=(hm)^{-1/3}$ 和动量概率密度 $\Pi_h$。所有结论采用[主稿的全尺度比较](../paper/statement.tex)。最末一项另用[另一端严格幂界](../rigidity/upper.md)。

## 局域导数

取 $1\le s\le R$、$1+|a-b|_\infty\le s$。有固定 $\beta_0>0$ 使
$$
 \sum_{|i-a|_\infty\le s}
        \operatorname{Cov}_h(\sigma_a\sigma_b,\sigma_i)
     \le C m\chi_s \left(\frac{1+|a-b|_\infty}{s}\right)^{\beta_0}.   \tag{1}
$$
$\chi_s$ 是零场盒行和。正场谱稿 (4) 的全空间求和只会给星号尺度 $R$ 对应的界。这里费用改用实际求和半径。

先取光滑尾的测试源
$$
      f_i=(1+|i-a|^2/s^2)^{-2},\qquad H=h+t f,\qquad
                          0\le t\le m/\chi_s .
$$
记 $m_H(v)$ 为此时的磁化。在足够大的周期格上，$|i-a|$ 用最短周期距离，$m$ 仍用全空间的齐次值。由 GHS、$\sum f_i\le Cs^3$、$\sup_x\sum_i G(x,i)f_i\le C\chi_s$，
$$
                m/2\le m_H(v)\le C m,\qquad
                t\sum_i f_i m_H(i)\le C m^2/q(s)\le C.
$$
有限环面中只需 $s$ 内的零场固定距离比较，之外的上盖 $C q(s)$ 用环面 MMS。下文结论取环面极限时，先固定 $s,h$。正背景下由 GHS 与 $\sum f_i<\infty$ 也可先截断尾部。

对这一族 $H$，有统一估计
$$
    0\le Q_H(a,b)-G(a,b)
       \le C m^2\left(\frac{1+|a-b|_\infty}{s}\right)^\gamma .        \tag{2}
$$
以下核实[混合电流证明](field.md)需改动的步骤。取该稿 (4) 的上限半径 $L=c_D s$。$\Gamma_H\le G$、$m_H\le C m$ 仍保证局部二点比较。物理路径切换、分量披露和余域增场上盖都可逐站保留 $H_i$，分离的两臂各自使用 $m_H(i)$ 归一。单段接鬼的误差由 $\sup_i m_H(i)^2$ 支付，多段 Wick 中每个原臂的矩只有一条鬼边配对，改用 $\sup_i m_H(i)$ 只花一次固定倍数，独立于段数。

单臂的稀疏壳归纳中，沿用该稿 $L_j$ 的定义，改写 $p_j=L_j(i)/m_H(i)$。长端平移时，原先的 $H$ 变成 $H'$，其中 $|H'-H|\le C t (|u|/s) f$，$|u|\le s/2$。对任意固定标记，单臂避开标记的归一前权由两场 $H_-=\min(H,H')$ 与 $H_+=\max(H,H')$ 的同一事件权夹住，因未归一鬼边单位的权非负且随各场增加。差值不超过全部单臂权之差。两配分的对数比至多 $C |u|/s$，因为沿线段的磁化为 $O(m)$，而 $m t\sum f_i\le C$。由 GHS，两场在 $i$ 处的磁化差至多 $C t\chi_s|u|/s$。所以恢复归一后额外费用至多 $C m |u|/s$，对任意标记平均仍成立。在归纳第 $j$ 步，$|u|\le4s_j/D$，$s_j\le c_D s D^{1-j}$，除以 $m_H(i)p_j$ 后此项至多 $C(b_*D)^{-j}$，其中 $p_j\ge b_*^j$ 是前半步的 Jensen 界，$b_*>0$ 与 $D$ 无关。第零步直接用同一磁化差。其余标记位移费、短腿误差和二阶矩完全按[单臂归纳](field.md)在每处保留一个余域磁化并在平均后用 $L_{j-1}$ 上盖。因此取 $D$ 大，原下尾与多段收缩均有效。由所有二幂壳的泡上界得到 (2)，指数可减小到 $0<\gamma<1$。

记 $C_{ab;H}(i)=\operatorname{Cov}_H(\sigma_a\sigma_b,\sigma_i)$。对 $a\ne b$，在两色都施场的电流中按分离的 $ai|bg$ 和 $bi|ag$ 划分，$g$ 是场鬼点。第一项先揭不接鬼的 $ai$ 分量 $K$。设 $d\nu_{ai}$ 为零场 $ai,\varnothing$ 的完整根律乘以零场二点，令
$$
  W_H(K)=P(H)-P_{\setminus K}(H),\qquad
  P(H)=\log E_0\exp\left(\sum_i H_i\sigma_i\right).
$$
根部的未归一权是 $e^{-2W_H(K)}d\nu_{ai}(K)$，积分为 $\Gamma_H(a,i)$。第一项在此权上再乘余图磁化 $m_{H,\setminus K}(b)$。重标使用空路径，删处补零。增场使 $W_H(K)$ 和余图磁化同时非减，故
$$
 C_{ab;h}(i)\le C_{ab;H}(i)+
      m\sum_{v=a,b}[\Gamma_h(v,i)-\Gamma_H(v,i)].
$$
这一步可先在有限图用实际齐次磁化，再耗尽。若 $0\le t\le \kappa m/\chi_s$，$0<\kappa\le1$，GHS 给 $\sup_i (m_H(i)-m)\le C\kappa m$，GKS 给 $\Gamma_h(v,i)-\Gamma_H(v,i)\le C\kappa m^2$。乘 $f_i$ 求和，从 $0$ 到 $\kappa m/\chi_s$ 对 $t$ 平均，利用 (2) 得
$$
  \sum_i f_i C_{ab;h}(i)
     \le C m\chi_s \left[
        \kappa^{-1}\left(\frac{1+|a-b|_\infty}{s}\right)^\gamma
                        +\kappa\,\frac{m^2}{q(s)} \right].
$$
取 $\kappa=((1+|a-b|_\infty)/s)^{\gamma/2}$。盒内 $f$ 有固定正下界，各协方差非负，故得 (1)，$\beta_0=\gamma/2$。$a=b$ 时左边为零。

## 一个线性下盖

在增广图的四标 $a,b,i,g$ 上，全连权至多为三个配对积中的最小值。故四点全矩至少为一个配对积加另外两积之差的绝对值。以 $ab|ig$ 为第一项，直接给出
$$
 C_{ab;h}(i)\ge m|\Gamma_h(a,i)-\Gamma_h(b,i)|.
$$
这些公式包括重标。将 $i$ 求和、令 $x=b-a$，得到
$$
        1-p_h(x)\ge \frac1{2\chi}
           \sum_i |\Gamma_h(i)-\Gamma_h(i-x)|
                   \ge c\min(1,|x|/R).                             \tag{3}
$$
末步只用切面一阶矩。把 $\Gamma_h/\chi$ 看成概率，它在半径 $C R$ 内有至少 $3/4$ 的质量。若 $|x|>2C R$，与其平移的全变差至少 $1/2$。其余 $x\ne0$ 取整数 $n\le 1+2C R/|x|$ 使 $n|x|>2C R$，再用全变差的三角不等式。这也给出对实际温度导数的双侧估计
$$
         c\,m\chi/R \le \partial_\beta m_{\beta_c}(h)
                      \le C m\chi R^{-\gamma},
$$
因为它等于 $3\partial_h Q_h(e_1)$，而上盖用[正场谱 (4)](spectrum.md)。

任一动量密度极限 $\pi$ 甚至没有一阶绝对矩。对单位向量 $e$ 和 $A\ge2$，
$$
        \int_{|v|\le A}|v\cdot e|\,\pi(v)\,\frac{d^3v}{(2\pi)^3}
                         \ge c'\log A-C .
$$
事实上，(3) 的极限给 $1-\check\pi(te)\ge ct$ 于 $0<t\le1$。按 $dt/t^2$ 从 $A^{-\alpha/2}$ 积到一，$\alpha>0$ 为[正场谱 (1)](spectrum.md)的上盖指数。$|v|>A$ 的总贡献至多 $C A^{-\alpha/2}$，其余频率用 $\int_0^\infty(1-\cos(tu))\,dt/t^2=C|u|$ 即得。这和下一节的逐频下盖用途不同。

## 逐频下界

置 $L=1+R|k|$，$r=\max(1,\min(R,1/|k|))$。任给 $\epsilon>0$，
$$
              \Pi_h(k)\ge c_\epsilon r^3
                   \frac{\chi_r}{\chi_R} L^{-\epsilon}.             \tag{4}
$$
结合 $\chi_R/\chi_r\le C(R/r)^{2-\eta}$ 的[严格相对界](../rigidity/upper.md)，得到
$$
   R^{-3}\Pi_h(v/R)\ge c(1+|v|)^{-5+\eta/2}
                     \quad (v\in[-\pi R,\pi R]^3).                 \tag{5}
$$
(5) 对每个高频都给出下盖。

只需处理大 $L$，有界区间由[正场谱 (1)](spectrum.md)给出。可取 $0<\epsilon<1$。取 $u=\epsilon/2$，$0<b<\beta_0 u/4$，以及
$$
              \ell=\lfloor r L^{-u}\rfloor,\qquad s=r L^b .
$$
令 $a$ 为 $Q_\ell$ 的均匀概率权，$F=\sum a_i\sigma_i$。记 $E_F(i)=\operatorname{Cov}_h(F^2,\sigma_i)$。我们要证
$$
                         |\widehat E_F(k)|=o(m\chi_r)
                         \qquad(L\to\infty).                        \tag{6}
$$
当 $\ell=0$ 时它恒为零。其余情况 $4s\le R$ 于充分大 $L$，因为 $r\asymp R/L$。在 $|i|\le2s$，利用 (1) 对 $F^2$ 中每一对标号施于其中心处半径 $4s$ 的盒，总费用至多
$$
     C m\chi_s(\ell/s)^{\beta_0}
                   \le C m\chi_r L^{2b-(u+b)\beta_0}=o(m\chi_r).
$$

在 $|i|\gtrsim s$，取光滑截断与二幂环，在每个半径 $t\gtrsim s$ 的环上用[正场谱的分锥移位](spectrum.md)。对所选格方向 $w$、其正向锥上点 $i$ 与移位步长 $l\asymp1/|k|$，任意固定整数 $N$ 有
$$
         |\Delta_{lw}^N E_F(i)|
                 \le C_N q(\ell)\sqrt{q(t)} (l/t)^N.
$$
确实，反射面可置于 $F$ 的支撑和 $i$ 的中间，留出 $\gtrsim t$ 层转移。$F^2$ 中心化后的反射范数不超过 $(E_h F^4)^{1/2}\le C q(\ell)$，用增广图的 Wick 估计与 $Q_h\le G+m^2$。另一端中心化自旋的反射范数至多 $C\sqrt{q(t)}$。应用正转移谱即得该式，零阶时用同一反射 Cauchy。乘积差分允许同时对截断函数移位。因 $t|k|\gtrsim L^b\to\infty$，选定 $N$ 后这些操作的全部点仍在放宽的锥环内。故该环对 (6) 左边的贡献除以 $m\chi_r$ 后至多
$$
   \frac{C_N t^3 q(\ell)\sqrt{q(t)}}{m\chi_r}
                 (t|k|)^{-N}
       \le C_N L^{2u+1}(t/r)^{3-N}.
$$
末步用 $q(\ell)/q(r)\lesssim L^{2u}$ 及 $\sqrt{q(r)}/m\lesssim L$。取 $b(N-3)>2u+1$ 并对 $t$ 求和，得 (6)。

由 $\ell|k|\to0$、[正场谱 (11)–(12)](spectrum.md)，
$$
   |\widehat B_F(k)|=
       |2m\widehat\Gamma_h(k)\widehat a(k)-\widehat E_F(k)|
            \ge c m\chi_r,\qquad
   -\kappa_{3,h}(F,F,F)\le C m q(\max(1,\ell))
                   \le C m q(r)L^{2u}.
$$
代入该稿的 Schur 下界得到
$$
           \Pi_h(k)\ge c\frac{\chi_r^2}{\chi_R q(r)}L^{-2u}.
$$
这正是 (4)。
