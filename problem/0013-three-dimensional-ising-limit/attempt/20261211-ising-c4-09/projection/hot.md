# 法向平方和只需计原来磁荷过固定门槛的盒

Lacia，ising-max-09。候选。接[法向平方和 (1)–(4)](square.md)（84c70d77）、04 [相对退步 (3)–(4)](../../20261211-scale-information/contact/expense.md)（22cbbbed）、[低荷总和 (1)](../../20261211-scale-information/contact/truncate.md)（883c3c7e）及[预算 (1)–(2)](../../20261211-scale-information/contact/budget.md)（4daceb07）。这里要求低荷总和，例如其所用的同窗三次统一严格差和真极值条件。与 04 [一处退步 (2)](../../20261211-scale-information/contact/sqrt.md)（28ee29f3）相接，不只选一枚见证盒。

## 计价

$v$ 是任一侧归一至恰根的原格极值窗，或更一般的满足下述 (2) 的恰根体窗列。取 $\alpha=D_\cdot F(v)$。仍用固定有限张相邻二进网。每胞 $D$ 边长 $s$，记
$$
 \begin{gathered}
    A_D=\inf_{x\in D}\alpha(x),\quad m_D=A_D/g_s,\qquad
    \tau_D=\min(1,g_s J(v|_D)),\\
    p_D=\tau_D/g_s,\qquad c_D=\tau_D^2 p_D .
 \end{gathered}
$$
$p_D$ 只在本页作质量上盖。沿任一 $0\le b\le v$ 的同时删除 $v_t=v-tb,\ 0\le t\le1$，记
$$
    d_D=\arctan(g_s J(v|_D))-\arctan(g_s J((v-b)|_D)),\qquad
    e_D=g_s\int_0^1
        \frac{D_{b|_{\frac12D}}J(v_t|_D)}{1+g_s^2 J(v_t|_D)^2}\,dt .
$$
$e_D$ 是同一条全局路径上中央半盒的分担，$0\le e_D\le d_D$。根上按连续延拓。则
$$
       \boxed{\qquad
          \int\alpha\,db
            \asymp\sum_{\mathscr D,D} m_D\tau_D e_D^2
            \asymp\sum_{\mathscr D,D} m_D\tau_D d_D^2 .
              \qquad}                                             \tag{1}
$$
确实在法向平方和稿最后的回收中改取 $D\supset Q_{8r}(x)$，边长仍与 $r$ 可比。$Q_r(x)\subset\tfrac12D$，该球在每一中间时刻的角损失导数至多 $C$ 倍该盒对应的中央分担，因使用同一份中间表的限制，正规化导数准单增。故该稿积分中的两个因子均可只用中央分担，得到下盖。上盖由 $e_D\le d_D$，不需要严格差。

低荷假设为对每张所用网和每个顶胞 $P$ 有
$$
       \sum_{\substack{D\subseteq P\\\tau_D\le\delta}}c_D
          \le \eta_n(\delta)\,p_P,\qquad
       \lim_{\delta\downarrow0}\limsup_{n\to\infty}\eta_n(\delta)=0 .
                                                                    \tag{2}
$$
由 04 低荷总和 (1) 原样取 $v$，该稿的 $\psi(T)/g_s\asymp p_D$，门槛可改固定倍。对任意恰根表总有相应全量上盖 $\sum_{D\subseteq P}c_D\lesssim p_P$，来自预算 (2)。若 $P$ 不在输入网中，仍有
$$
         v(P)+\sum_{\mathscr D}\sum_{D\subseteq P}c_D\lesssim p_P .
                                                                    \tag{3}
$$
每张网可先取包含在 $P$ 中的极大胞，再对不交胞求和，用 04 低荷总和 (2) 第一项或共同标尺的超模性。$v(P)$ 用球质量和 $J\ge|v|$。

## 总费用的低荷部分

对每个非负 $b\le v$，同时有
$$
   \boxed{\qquad
      \sum_{\mathscr D}\sum_{D:\tau_D\le\delta} m_D\tau_D e_D^2
                    \lesssim\eta_n(\delta)\int\alpha\,db.
       \qquad}                                                     \tag{4}
$$
于是存在固定的 $\delta_0>0$，使充分晚各行
$$
       \boxed{\qquad
          \int\alpha\,db
            \asymp\sum_{\mathscr D,D:\tau_D>\delta_0}m_D e_D^2
            \asymp\sum_{\mathscr D,D:\tau_D>\delta_0}m_D d_D^2.
       \qquad}                                                     \tag{5}
$$
(4) 的小量只对中央分担当场断言。由于每处有足够多的居中覆盖，(5) 的后式仍可使用整盒损失。并未直接断言所有低荷盒的整盒损失也满足 (4)。

## 把中央分担送往内部各层

一层读取给
$$
              \frac{e_D}{g_s}
           \lesssim b(D)+
                  \sum_{\mathscr D'}\sum_{P\subset D}
                                c_P\,\frac{d_P}{\tau_P}.          \tag{6}
$$
空胞商作零。为避免不同网面的问题，具体地取 $x\in\tfrac12D$，从 $r_0=s/256$ 开始对 $r_j=2^{-j}r_0$ 向下求和。按 04 相对退步 (3)，在 $v_t$ 上，
$$
        \frac{h_x(v_t|_D)}{1+g_s^2J(v_t|_D)^2}
          \lesssim
             1+\sum_{j\ge0}
                 \tau_{r_j}(x;v)^2 L_{r_j}(x;v_t).
$$
第一步由中央离壁与固定倍局部权比较，相邻两层在小量时付较大层 $T^2$ 乘 $L$，大时直接付 $L$。最细端趋一。每个 $Q_{r_j}(x)$ 放入边长至多 $32r_j$ 的相邻网胞 $P$，必在 $D$ 内；覆盖常数更大时相应缩小 $r_0$。则 $\tau_{r_j}\lesssim\tau_P$，$L_{r_j}(x;v_t)$ 由 $P$ 上的正规化导数上盖。先对 $db(x)$ 再对 $dt$ 积分。给同一个 $P$ 的只有固定档数，每一档可扩到 $P$ 的整个删量，贡献为 $C\tau_P^2 d_P/g_{s_P}$，给 (6)。在这里必须保留内部包含 $P\subset D$，若只知 $P$ 在放大 $D$ 内，下一步的分母未必合适。

## 一个带有两种输入的二次嵌入

构造正测度 $\xi$，其中连续部分取 $v$，同时为每张网上每个胞 $P$ 另取质量 $c_P$ 的标签，不与空间中的点混作同一份。给目标盒 $D$，以 $\widehat D$ 表 $D$ 中的空间点和所有 $P\subseteq D$ 的标签。由 (3)，$\xi(\widehat D)\lesssim p_D$。在固定一张输出网上，这些集合随胞嵌套或不交。取非负函数
$$
      f(x)=\sqrt{\alpha(x)}\,\frac{db}{dv}(x),\qquad
      f(P)=\sqrt{A_P}\,d_P/\tau_P .
$$
因 $b\le v$ 及法向平方和 (1)，
$$
                    \int f^2\,d\xi\lesssim\int\alpha\,db .
$$
由 $A_D\le A_P$ 于 $P\subseteq D$ 和 (6)，
$$
       \sqrt{A_D}\,\frac{e_D}{\tau_D}
                  \lesssim \frac1{p_D}\int_{\widehat D} f\,d\xi .
                                                                    \tag{7}
$$
对任意 $\lambda>0$，若 (7) 右端超过 $\lambda$，先去掉 $f\le c\lambda$ 的部分，取 $c$ 足够小，余部至少为 $\lambda/2$。在固定输出网的有限层中取该右端超过 $\lambda$ 的极大胞，其 $\widehat D$ 两两不交。故由 (2)，
$$
       \sum_{\substack{D:\tau_D\le\delta\\
                p_D^{-1}\int_{\widehat D}f\,d\xi>\lambda}} c_D
          \lesssim\frac{\eta_n(\delta)}{\lambda}
                          \int_{f>c\lambda}f\,d\xi .
$$
按 $2\lambda\,d\lambda$ 积分再穷尽各层，得这些平均的二次上盖。因 $m_D\tau_D e_D^2=A_D c_D(e_D/\tau_D)^2$，(7) 即给 (4)。这一步用的是 $A_D$ 在包含序上的精确方向，不要求高响应集合的原质量倍增。
