# 正壁只有一条三次幂传递，其余有统一幂隙

## 1　不预设临界尺度不变性

在[有序配对稿](dcone.md)的题定纯正壁中，记 $\rho_w=\sigma_{(w,1)}$，$w\in\mathbb Z^2$，$\Gamma$ 为协方差。采用该稿及[正壁混高 (1)](dlpair.md)的候选输入。以下是候选定理。存在真实局部函数上的线性泛函 $L$，以及统一的 $C,\gamma>0$，满足

* $L(1)=0$，$L(\rho_w)=1$，水平平移不变，在递增读数上非负。
* $U$ 支在任一壁心 $w$ 半盒 $B_s^+(w)$，$F$ 支在 $B_R^+(w)$ 外，$1\le s\le R/4$，则
$$
 \begin{split}
       |L(U)| &\le C s^3 E|U|,\\
  |\Gamma(U,F)-L(U)\Gamma(\rho_w,F)|
           &\le C(s/R)^{3+\gamma} E|U| E|F| .                       \tag{1}
 \end{split}
$$
* 高度 $s$ 的磁点满足
$$
             L(\sigma_{(w,s)})=\lambda_s\asymp s^3g_s.              \tag{2}
$$
此时 (1) 第二行的 $E|U|$ 可换成 $g_s$。特别两处相距 $R$ 的壁心 $w,w'$ 给出
$$
 \begin{split}
 &\left|\Gamma(\sigma_{(w,s)},\sigma_{(w',t)})
                -\lambda_s\lambda_t\Gamma(\rho_w,\rho_{w'})\right|\\
 &\hspace{8mm}\le C \frac{\lambda_s\lambda_t}{R^6}
                          \big[(s/R)^\gamma+(t/R)^\gamma\big]
                         \quad(1\le s,t\le R/16).                   \tag{3}
 \end{split}
$$
特别地局部任意两种同 $L$ 微扰间的差在远方都多付一个幂。还未断言 $R^6\Gamma(\rho_0,\rho_{R e_1})$ 有全极限。

## 2　锥收缩适用

沿[配对稿](dcone.md)的面列，以高度 $r_i/3$ 和 $3r_i$ 的两个小磁窗为内外端，窗宽为 $r_i/20$，除以体积及 $g_{r_i}$。各自中心化，投影到本面，得 $a_i,b_i$。它们递增，前者进正向锥，后者进对偶锥，且
$$
        \|a_i\|_\infty+\|b_i\|_\infty\le C,\qquad
                   \langle T_{ij}a_i,b_j\rangle\asymp P_{ij}
                            \quad(j\ge i).
$$
上确界用固定距离赔率及磁窗矩，下盖由最近邻分隔把内积复原为两窗协方差再用[混高 (1)](dlpair.md)。$j=i$ 时亦然。

现在可逐条件使用[奇奇传递稿的抽象收缩证明][con]。其第 1 节归一化 $\rho_i^N=\langle T_{iN}a_i,b_N\rangle$ 在此可直接用 $P_{iN}$ 比较，所有 $S_{ij}=(\rho_j^N/\rho_i^N)T_{ij}$ 及伴随的一步以上 $2\to\infty$ 界由[配对稿 (1)](dcone.md)。该证明的 (2) 只需从两端先各走一步得有界消息，若各走两步仍有信号，则用[配对稿 (2)](dcone.md)于中间块。其 (4) 使用的正、反向锥恰互为对偶，任意有号输入的差分解由配对稿第 2 节。故该稿两枚等质量消息的锥投影和最后固定长度核收缩不变，给出
$$
  \left\|T_{ij}u-\frac{\langle T_{iN}u,b_N\rangle}
                    {\langle T_{iN}a_i,b_N\rangle} T_{ij}a_i\right\|_2
        \le C P_{ij}D^{-\gamma(j-i)}\|u\|_2,\qquad N\ge j\ge i\ge i_0 .
                                                                    \tag{4}
$$
此处只移用 Hilbert 空间论证，没有对正壁断言翻号对称或奇奇分区。

## 3　固定一枚微观参考

壁心先取零。设 $b_N$ 如上。对固定 $U$，定义
$$
                L_N(U)=\frac{\Gamma(U,b_N)}{\Gamma(\rho_0,b_N)} .
$$
分母可比于 $r_N^{-3}$，由[混高](dlpair.md)和分隔。故 $|L_N(U)|\le C s^3 E|U|$，取 $r_N\gg s$。把 $U,\rho_0$ 的中心化预测分别取到半径 $r_i\asymp s$、$r_i\ge4s$ 的面，确保 $i\ge i_0$。它们的上确界分别至多 $C E|U|, C r_i^{-3}$。应用 (4) 于预测之差，系数取 $L_N(U)$，则主项恰为零。取 $r_j\asymp R$ 且 $4r_j\le R$，$F$ 从外部预测到此面，固定缓冲付 $CE|F|$。得到 (1) 第二行，暂用 $L_N$，一致于 $N\ge j$。倍率不足时直接用[正壁上盖](dlwall.md)。

特别以 $b_M$ 作远端，对 $N\ge M$ 得
$$
                   |L_M(U)-L_N(U)|\le C s^3(s/r_M)^\gamma E|U|.
$$
于是有唯一极限 $L$，递增非负由 FKG。按高度 $s$ 的磁点在自身清洁壁先作预测可得 $g_s$ 增益，(2) 用比值和混高界。

若改以 $w$ 为中心构造，平移给出 $L_w$。在同一份远窗 $b_N$ 上用两种展开并令 $N\to\infty$，得 $L(U)=L_w(U)L(\rho_w)$。故 $w\mapsto L(\rho_w)$ 是正乘法特征，且由混高界对每个固定 $w$ 先令 $N\to\infty$ 后有共同上下盖。只可能恒等于一。最后对 (3) 两端各预测到水平间距的 $1/4$ 倍半盒壁，分别有模上盖 $C\lambda_s R^{-3},C\lambda_t R^{-3}$。由 (1) 对任意外读数成立，故每个预测替成相应首项有上述模上盖乘各自小幂的上确界误差。相乘即证。

[con]: ../../20261211-tangent-uniqueness/thermal/contraction.md
