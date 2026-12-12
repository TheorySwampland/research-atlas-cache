# 远楔上的增长快度与实时间窗口

用[整楔推进 (1)](wedge.md)及其全部输入，沿用 $W_\pm(L)$、$\mathcal W_\pm(L)$、$\alpha_s$、$\tau_p$、$C^\sharp$、$\omega_n$。以下上确界先在固定 $L$ 的整个单位球和指定实参数区间取，再取 $n$ 上极限。记 $\|C\|\le1$，$C\in\mathcal W_+(L)$，负楔同样成立。没有对 $C$ 本身施加时间光滑条件。

## 快度可增到余量尺度的对数

对 $2\le M\le L$，
$$
   \boxed{\quad
        \limsup_n\sup_{C,\,|s|\le\log(L/M)}
               |\omega_n(\alpha_s C)-\omega_n(C)|\le C_1 M^{-c}.
          \quad}                                                       \tag{1}
$$
这里 $c$ 可取[一步稿 (1)](wedge.md)中的幂。事实上令 $q_+=x+t,q_-=x-t$，右楔中 $q_+,q_->L$，$\alpha_s$ 使两坐标分别乘 $e^s,e^{-s}$。因此在步长不超过一的同向实推进后，剩余测试属于余量至少 $e^{-|s|} L$ 的同一楔代数。在每个整数步和末尾剩余一步使用一步稿，误差求和至多
$$
          C\sum_{0\le j\le\log(L/M)} (L e^{-j})^{-c}\le C' M^{-c}.
$$
这个和对固定 $L$ 有限，可以依次取上极限。这里没有把一份平滑核用大推进一次性拉伸到整段。

## 实时间及纵向位置平移

取 $p=(p_0,p_1,0)$。存在 $\kappa>0$，对 $L\ge2$ 和 $0\le T\le L$，
$$
   \boxed{\quad
      \limsup_n\sup_{C,\, |p_0|+|p_1|\le T}
                   |\omega_n(\tau_p C)-\omega_n(C)|
                    \le C_2\left(\frac{1+T}{L}\right)^\kappa .
          \quad}                                                       \tag{2}
$$
特别 $T=o(L)$ 的整个实时间窗上误差趋零，$T=L^a$、$a<1$ 时为严格负幂。原始[远区时间上盖 (1)、(4)](../../shell/ground/remote.md)中梯度尾的幂 $\epsilon$ 可以任意小而固定。横向平移不能通过同一条纵向推进缩短，此处不把它列入 (2)。

先取只改变一个零方向 $q_\pm$ 的平移，改变量绝对值不超过 $T$。可假定 $1+T\ll L$，否则直接用常数上盖。取 $2\le M\le L/2$，令 $s$ 的符号使这一零方向缩短，$e^{|s|}=L/(2M)$。原算子和移后算子都在余量 $L/2$ 的右楔内，对二者分别使用 (1)，各付 $C M^{-c}$。现在比较
$$
                \alpha_s(\tau_p C)=\tau_{\Lambda_s p}(\alpha_s C)
                      \quad\text{与}\quad \alpha_s C .
$$
$\alpha_s C$ 至少有余量 $2M$，新的平移长度至多 $C T M/L$。由[远区平移 (4)](../../shell/ground/remote.md)得总上盖
$$
                   C M^{-c}+ C (T M^{1-\epsilon}/L)^{1/3}.          \tag{3}
$$
若平移超过该稿的常数范围，第二项改常数倍仍由平凡估计成立。取 $M=(L/(1+T))^{1/2}$，得所需上盖，$\kappa=\min(c/2,1/6)$ 即可。一般 $p$ 按两个零方向依次平移，第一步后尚有 $L-T$ 的余量。故 $T\le L/4$ 用同一证明，余下的 $T$ 直接取常数上盖。

## 在接近整楔的实时间段内配对两端

若 $2\le M\le L$，任意 $p=(p_0,p_1,p_2)$ 满足 $|p_0|+|p_1|\le L-M$，则 $\tau_p C\in\mathcal W_+(M)$。因 $(\tau_p C)^\sharp=\tau_{j p}(C^\sharp)$，
$$
  \boxed{\quad
      \limsup_n\sup_{C,p,\,|s|\le1}
          |\omega_n(\alpha_s \tau_{j p}(C^\sharp))
                       -\omega_n(\tau_p C)|\le C_3 M^{-c}.
         \quad}                                                        \tag{4}
$$
同一段可将第一项改成不反射的 $\alpha_s\tau_p C$。还可将 $|s|$ 放宽到 $\log(M/M')$，上盖按 $M'$ 取，$2\le M'\le M$。这对 $|p_0|\le L-M$ 的实时间段给出两边的反射对应，特别负侧时间为 $-p_0$。这里并未从 (2) 推出 $|p_0|$ 为 $L$ 固定比例时原时刻与零时刻的差趋零。两者应当分开使用。
