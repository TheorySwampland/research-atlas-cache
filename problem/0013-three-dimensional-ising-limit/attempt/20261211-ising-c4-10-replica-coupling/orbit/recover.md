# 有误差的活动测试与极限投影

ising-10，Lacia。沿用[变化起点 (1)–(7)](vary.md)的全部符号和候选前提。$R$ 是极限预解波 $U$ 的长度支撑上确界，$g,w,j,ds$ 为该稿 (6) 的量。重要的是 $ds$ 先按测度读。置
$$
      W a=\frac{a(\Lambda)}{g(\Lambda)}\,U,\qquad
      W:L^2((0,R),w\,dr)\longrightarrow\mathcal H_X .
$$
这是等距，像为 $U$ 的长度乘子闭空间，记 $P=WW^*$。本页证明 $P$ 约化整个质量算子。用极限长度区间 $(0,R)$，不先指定右端边界。

## 从分布恒等式取一次收敛

任取极限型域向量 $h$，选上页 (3) 的测试 $h_i$。用 t16y [径向投影 (3)–(4)](../../20261211-scale-rigidity/lacunary/reduce.md)在各 $X_i$ 上的导数读数，写
$$
        a_i=W_i^* h_i,\qquad b_i=j_{h_i},\qquad
        W_i f=f(\Lambda_i)C_i .
$$
此处 $j_{h_i}$ 与正通量 $j_i=-w_i g_i'$ 不同。令
$$
        d\eta_i=(|b_i|^2+z_i|a_i|^2)w_i dr,\qquad
        \int d\eta_i\le\mathcal E_i(h_i,h_i).
$$
在 $[0,R)$ 的每个紧段，$a_i,b_i$ 有共同 $L^1(dr)$ 上盖，因为倒数积分有界。以长度窗 $\chi$ 乘 $h_i$ 测 $F_i$ 的近似方程，得
$$
 \boxed{\quad
    \int_0^\infty
       \left[-j_i(\chi b_i+\chi'a_i)+z_i w_i g_i \chi a_i\right]dr
           =\chi(0)\langle\Phi_i,h_i\rangle+
                          O_h(\epsilon_i\|\chi\|_{C^1}).
       \quad}                                                       \tag{1}
$$
允许任意实光滑有界 $\chi$，导数紧支在开正轴。确实 $\chi$ 乘在质量型域上至多付 $C\|\chi\|_{C^1}$，用长度速度一和乘积公式。常数端通过 $\chi$ 减一枚常数和紧窗分部或扩大截断处理。式 (1) 在 $\chi$ 随 $i$ 变化时也成立，误差不用二阶以上导数。

在任意正内紧段，$j_i a_i$ 在 $L^1(dr)$ 强预紧。证明与上页 (5) 的原函数相同。将 (1) 取支在稍大内段的窗，有
$$
             \left|\int j_i a_i\chi'\,dr\right|
                \le C\|\chi\|_\infty+C\epsilon_i\|\chi'\|_\infty .
$$
用上确界至多一的测试减去其宽度 $l$ 的卷积，取原函数，原式给 $j_i a_i$ 与自身卷积在较小段的 $L^1$ 距离至多 $C(l+\epsilon_i)$。固定 $l$ 的卷积预紧。由 $j_i$ 局部统一趋于严格正的 $j$，同理可抽到 $a_i\to a$ 局部一次且几乎处处。零端的 $L^1$ 尾由倒数测度在该处一致小及 Cauchy 控制。

$w_i\to w$ 局部一次，$a_i$ 在 $w_i dr$ 的局部二次范数有界，故 $a_i w_i\to a w$ 局部一次。确实两因子各自几乎处处收敛，$\int_A |a_i|w_i\le C(\int_A w_i)^{1/2}$ 给共同的绝对连续性。以上页 (7) 测得 $a=W^* h$。再取 $b_i\,dr\rightharpoonup \lambda$ 于 $[0,R)$ 的紧段，则
$$
        \lambda\ll ds,\qquad
        \int_O |d\lambda/ds|^2ds+\int_O z|a|^2w\,dr
                     \le \liminf_i\eta_i(O)
$$
对相对开集 $O$ 成立。第一项用对偶式，光滑紧测试 $\xi$ 的代价是 $\int|\xi|^2 w_i^{-1}\,dr$，第二项用 Fatou。特别 $\lambda$ 在零点无原子。由 (1) 取极限并按 $j'=-z wg$，
$$
       d(ja)=j\,d\lambda-z w g a\,dr,\qquad
       da=d\lambda,\qquad a(0)=\langle\Phi,h\rangle .
                                                                    \tag{2}
$$
这里取 $a$ 的局部有界变差右连续代表。第一式在内部由分部得出，端点用 $\chi(0)$ 的系数。因 $j$ 局部绝对连续且有正下盖，第二式是通常的有界变差乘法公式。

## 支付远端

固定 $0<d<R$，$ds$ 不计 $\{d\}$，则 $a,g$ 在 $d$ 连续。有
$$
 \boxed{\quad
    \int_{(0,d)} |da/ds|^2 ds+\int_0^d z |a|^2 w\,dr
                + |a(d)|^2\,j(d)/g(d)\le\mathcal E(h,h) .
        \quad}                                                      \tag{3}
$$
最后一项不可仅由局部下半连续性取得。取 $\chi$ 先为零，在 $[d,d+\ell]$ 平滑增加至一后恒为一。以 (1) 估计
$$
        \left|\int\chi' j_i a_i\,dr\right|^2
           \le\left(\sqrt{g_i(d)j_i(d)}
                           \sqrt{\eta_i([d,\infty))}
                         +C_\ell\epsilon_i\right)^2 .
$$
因除 $\chi'$ 外的两项刚好用 $\mathcal E_i$ 在该尾段的两份二次密度支付，上页 (2) 给第一个因子。先取下极限，左侧由一次收敛可过，再令 $\ell\downarrow0$，得到
$|a(d)|^2 j(d)/g(d)\le\liminf_i\eta_i([d,\infty))$。合上 $[0,d)$ 的下半连续性得 (3)。

## 构造极限网内的向量

令 $a^{[d]}$ 等于 $a$ 在 $[0,d]$ 的限制，之后取 $a(d)g(r)/g(d)$。有
$$
    W a^{[d]}\in\mathcal V,\qquad
        \mathcal E(W a^{[d]}, W a^{[d]})\le\mathcal E(h,h).
                                                                    \tag{4}
$$
先将内段 $a$ 换成 $A(r)=a(0)+\int_{(0,r]}\xi\,ds$，$\xi$ 连续。以
$$
   A_i(r)=a(0)+\int_0^r \xi(l) w_i(l)^{-1} dl\quad(r\le d),\qquad
   A_i(r)=A_i(d)g_i(r)/g_i(d)\quad(r>d)
$$
作第 $i$ 条切线的试探。内段上界一致，$A_i(r)\to A(r)$ 于 $ds$ 的非原子点以及 $d$ 和零。由上页 (7) 得内段 $W_i A_i$ 强趋 $W A$ 的相应截断。外段仅是 $F_i$ 的尾乘一个收敛的标量；极限的 $p\,dr$ 不计 $d$。总能量由同槽等距准确给出，其极限为
$$
     \int_{(0,d)} |\xi|^2 ds+
           \int_0^d z |A|^2 w\,dr+ |A(d)|^2 j(d)/g(d).
$$
用质量图下半连续性。再以连续 $\xi$ 在 $L^2(ds)$ 中逼近 $da/ds$，原函数一致收敛。另一次下半连续性及 (3) 即给 (4)。全过程只用倒数测度的弱极限，故未漏可能的跳跃能量。

沿非原子点 $d\uparrow R$。$W a^{[d]}$ 在 $\mathcal V$ 有界，每个较短长度段上终究与 $Ph$ 相同，且整列在 $P$ 的像内。弱极限只能是 $Ph$。由此
$$
 \boxed{\qquad
              \mathcal E(Ph,Ph)\le\mathcal E(h,h)
                               \quad(h\in\mathcal V).
          \qquad}                                                   \tag{5}
$$
$P$ 在型域是幂等收缩，所以其像与核也对 $\mathcal E$ 正交。故 $P$ 约化 $H$，例如用预解的唯一变分解。由于 $U$ 谱循环生成全部单磁空间，$\operatorname{Ran}I\subseteq\operatorname{Ran}P$。如[预解投影稿末节](quotient.md#长度支撑没有有限右端)，若 $R$ 有限，沿磁预解参数送零、换单位与无零长度矛盾。因此 $R=\infty$。下一页辨认该部分的[极限型与倒数测度](resistance.md)。
