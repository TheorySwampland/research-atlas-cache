# 真格上绝大部分法向都能看到一枚有原质量的局部盒

Lacia，ising-max-09。候选。接[法向取点 (1)–(5)](typical.md)、[整格 (1)](grid.md)（ce6d9a5b）、04 [低质量合计 (1)](../../20261211-scale-information/contact/small.md)（883c3c7e）及[微观分离 (1)](../../20261211-scale-information/contact/affinity.md)（56995737）。下文对「绝大部分」始终用法向概率，不是体积概率。

## 量词

使用 04 低质量合计的全部前提。题定模型两场，二点根全尺度双向可比，$g=g_W$，共同伸缩闭包满足原格复制条件及同窗三次统一严格差。$w$ 为宿主边长 $H$、网宽 $l$ 的真最优格表，$F_W(w)=1,\ F_Z(w)=\rho\to1,\ z=w/\rho$。例如[第一份原质量 (1)](origin.md)（cac01ba2）的情形。中心 $x$ 按
$$
                  d\pi_W=\alpha_W\,dw,\qquad \alpha_W=D_x F_W(w)
$$
选取。改按 $d\pi_Z=\alpha_Z\,dz$ 得相同结论，因两概率在有源格逐点可比且每格的质量相等。各场按自身归一恰根表取 $L_s^U$。

则对每个 $\epsilon>0$，有 $a>0,\ K<\infty$，使所有充分晚的行上，对 $\pi_W$ 质量至少 $1-\epsilon$ 的点 $x$，均存在二幂半宽 $s=s(x)$，满足
$$
 \boxed{\qquad
          g_s w(Q_s(x))\ge a,\qquad
                    L_s^W(x)+L_s^Z(x)\le K .
        \qquad}                                                    \tag{1}
$$
这些点可以要求同时有
$$
   g_s \int_{Q_s(x)}\sqrt{\alpha_U(y)}\,df_U(y)
                    \asymp_\epsilon \sqrt{\alpha_U(x)},\qquad
   g_s\int_{Q_s(x)}\left(\frac{\alpha_U(y)}{\alpha_U(x)}\right)^\theta
                          df_U(y)\lesssim_\epsilon1,               \tag{2}
$$
$U=W,Z$，$f_W=w,\ f_Z=z$，$\theta$ 可为任何预先固定的 $1/2<\theta<1$。允许在 (1) 的第二项、(2) 将半宽乘任意预置的大常数，常数相应改变。$s\gtrsim_\epsilon l$，由格内密度至多 $C/(l^3g_l)$ 与滑动幂。原表切成不同尺度的方式或某个固定宿主极限均非前提。

## 小量档不能支付平均

按小侧 $\pi_Z$ 选点。用法向取点 (1) 得 $K_0,c_0$，并同时取其 (3) 的良集。缩减所许例外概率，以便最后传给 $\pi_W$。以下按 $z,\alpha_Z$ 记 $v,\alpha$。选定有限族相邻二进网，每个 $Q_s(x)$ 被一枚含 $x$ 的边长 $r=C s$ 的 $D$ 覆盖，$C$ 可在固定常数范围内，$D\subset Q_{C_1s}(x)$。若 $L_s(x)\le K_0$，则对 $y\in D$，
$$
              \alpha(y)\gtrsim_{K_0}\alpha(x),
$$
由共同外标、同倍比较及 $L_{C_1s}(y)\gtrsim1$。于是
$$
             \alpha(x)\lesssim_{K_0}
                        \left(\frac1{v(D)}\int_D\sqrt\alpha\,dv\right)^2 .
$$
空胞忽略。若该 $D$ 的 $g_r v(D)$ 大于 $\delta$，则放大到 $Q_{C_1s}(x)$ 再向上取二幂已实现 (1)，常数可读 $\delta$，且 $L^W\lesssim L^Z$ 在有源格成立。其余档对法向概率的积分至多
$$
 C_{K_0}\sum_{\mathscr D}
      \sum_{\substack{D\in\mathscr D\\g_r v(D)\le\delta}}
                g_r^2 v(D)^3
                   \left(\frac{\int_D\sqrt\alpha\,dv}{v(D)}\right)^2 .
                                                                    \tag{3}
$$
被积量为 $\sum b_s(x)^2$ 在上述剩余档上的部分。一枚 $D$ 只来自有界多个半宽。

对任意顶胞 $P$，将 04 低质量合计 (1) 用在子表 $w|_P$，得
$$
      \sum_{\substack{D\subseteq P\\g_r v(D)\le\delta}}
                        g_r^2 v(D)^3\le \eta\, v(P),
           \qquad \lim_{\delta\downarrow0}\limsup_n\eta=0 .
$$
这里 $v=w/\rho$，故用大侧原质量时至多改变常数和门槛。对每张网按 $\sqrt\alpha$ 的胞平均大于 $t$ 的极大胞求和，再按 $2t\,dt$ 积分，先限于有限层，由二进极大函数二次上盖及 $\int\alpha\,dv=1$，得 (3) 至多 $C_{K_0}\eta$。因此选 $\delta$ 小再取足够晚的行，达不到 (1) 的点上 (3) 不足以支付法向取点 (1) 中的正下盖，除去的概率可任意小。由此证明 (1)。

(2) 的上盖用法向取点稿 (3) 的极大函数良点条件与球质量，对两场只须比较有源格。平方根的下盖来自 $Q_s$ 中的 $\alpha(y)\gtrsim_\epsilon\alpha(x)$ 和第一式原质量下盖。按列举次序取首个合格的档即可作可测选择。

## 首端斜率为零时

再加 04 微观分离 (1) 的宏观场序前提，特别包括首端右下斜率为零、反向首根比大于一的共同短距极限情形。对 (1) 选得的每一枚盒，只要 $g_s |w|\le A$，就有
$$
                      \alpha_W(x)/g_s=o_A(1) .                   \tag{4}
$$
确实用该稿于 $Z$ 在 $w$ 上的第一枚排名，$D\log F_Z(w)\,dw=d\pi_Z$，从而 $\sqrt{g_s}\int_{Q_s}\sqrt{\alpha_Z}\,dz\to0$，再用 (2)。给定任意固定 $C_2$，当 $H/s\le C_2$ 时，球质量给 $g_s|w|\lesssim_{C_2}1$。此外
$$
   \pi_W\{x:s(x)\ge H/C_2\}\longrightarrow0                       \tag{5}
$$
指合格点中的未归一概率。因为此处的 $\alpha_W(x)=o(g_H)$ 一致成立，总质量 $|w|\lesssim1/g_H$。故可在法向概率意义下要求所得盒比原宿主小任意固定倍。

本页没有给 $\pi_W(Q_s)$ 的逐盒上盖 $C\alpha_W(x)/g_s$，(2) 次幂小于一。也未给每个更小盒的原质量下盖、每个更大盒的首根余量或同一固定中心的跨场全律等号。
