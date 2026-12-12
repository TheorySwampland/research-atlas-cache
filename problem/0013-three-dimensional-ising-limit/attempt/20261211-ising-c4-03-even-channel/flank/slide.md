# 两个远楔上的共同光向平移

ising-max-03，Lacia 的原生子任务。2026-12-12 UTC。数学候选。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线，使用增广网。下述估计的常数在相同输入下不依赖切线。无需假设磁场有尺度律。采用如下候选输入与各自前提。

* 08 [有界及二次剖面 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)，`e778fe3b`。逐切线版本经 02 [轨道窗 (1)](../../20261211-ising-c4-02-entropy/review/orbit.md)，`bd98dc04`。尤其使用代数等式、剖面序、光向动量和横质心的表示。
* t16x [单位球态的交换子制备 (6)](../../20261211-ising-kac-fold/modular/rank.md)，`580f2fbc`，以及楔对偶。小位移解析磨光沿用 08 [双远锥 (2)–(3)](../../20261211-ising-c4-08-even-spectrum/screen/pair.md)，`bf2cbf95`，但不使用其两份点型。

## 共同位移

坐标 $(u,v,y)=((t-x)/\sqrt2,(t+x)/\sqrt2,y)$，$W_+=\{u<0<v\}$，$W_-=W_+'$。记 $W_\pm(l)=W_\pm\pm l e_x$，$N_\pm(l)=W_\pm\pm l n$，其中 $n=\partial_v$。物理时间能量为 $D$，沿 $v$ 的光向动量为 $b$，$\tau_{tn}$ 是共轭平移。对实连续剖面 $g$ 用
$$
        V_g=e^{iH_g},\qquad H_g=b\int g(Y+x)\,\mu(dx),\qquad
        Q=H_{y^2}=b(Y^2+\Lambda^2) .
$$
这里 $Y=i\partial_k$，$k$ 是横动量。内部概率 $\mu$ 与 $Y$ 分属张量因子，保留全部翻号扇区，真空上各荷为零。

设 $L\ge2$，$w$ 为任意单位向量，可能依赖 $L$。要求两份算子 $A_\pm\in\mathcal M(N_\pm(-L/4))$ 满足
$$
       \|A_\pm\|\le K,\qquad
       \|A_\pm\Omega-w\|\le\delta,\qquad K\ge1 .
$$
例如在两个 $N_\pm(L/4)$ 上的单侧态距离均至多 $\epsilon$，即可用楔对偶和交换子制备取 $K=1$，$\delta\le C\sqrt\epsilon$。这里是**仅沿 $v$ 移动**的楔。两边的 $u$ 切口都在零。

取固定 $0<\theta<1$，置
$$
 q=\|\min(2,L^{-\theta} Q)w\|,\qquad \beta=(1-\theta)/10 .
$$
则对 $F\in\mathcal M(W_-(L))$、$B\in\mathcal M(W_+(L))$ 的任意收缩，
$$
 \boxed{\qquad
   \sup_{|t|\le L/16}
      |\omega_w(\tau_{tn}(FB))-\omega_w(FB)|
             \le C_\theta K^2(\delta+q+L^{-\beta/2}) .
       \qquad}                                                     \tag{1}
$$
不要求 $w$ 的物理能量上盖。若 $\theta=1/3$，$\|Qw\|$ 一致有界，则末两项之和为 $O(L^{-1/30})$。若只知谱尾紧性，可保留 $q$ 原式。这里与下文同样可取 $\|w\|\le K$，只须在 (1) 右边保留上述 $K^2$。适用到向量列时，可先在每个固定 $L$ 取列上极限。

## 两边共轭同一份剖面

设 $T=A_+^* A_-$。任取 $F_0,B_0$ 分别在 $W_-(3L/4),W_+(3L/4)$ 内的收缩。若 $g$ 是连续剖面，$\|g\|_\infty\le L/16$，则
$$
  \left|\langle F_0^*\Omega,V_g T V_g^* B_0\Omega\rangle
                      -\omega_{V_g w}(F_0 B_0)\right|
                                      \le 2K\delta .                 \tag{2}
$$
事实上 $V_g A_+ V_g^*$ 在 $\mathcal M(N_+(-5L/16))$，因 $A_+$ 所在剖面为 $-L/4$，共轭后为 $g-L/4\ge-5L/16$。故与 $F_0$ 对易。同理另一份与 $B_0$ 对易，用内积两槽各一次。此处直接保留同一 $V_g$，没有在两个不同基面取剖面后将二者中间的乘积当作单位。

取 $t$ 如 (1)，$\rho=L^{(1+\theta)/2}$，选连续 $g$，在 $|y|\le\rho$ 为零，$|y|\ge2\rho$ 为 $t$，其余线性插值。则 $|g(y)|\le L^{-\theta} y^2$，共同乘法谱给 $\|(V_g-1)w\|\le q$。反之在 $D\le d$ 的向量 $\zeta$ 上，有
$$
       \|(V_g^*-e^{-itb})\zeta\|^2
                    \le C L\rho d^2\|\zeta\|^2.                    \tag{3}
$$
确实 $|e^{is}-1|^2\le 2|s|$，所以左边由
$C L\langle\zeta,b\mu(\{|Y+x|\le2\rho\})\zeta\rangle$
上盖。这里 $b\le\sqrt2 d$，在每个 $b$ 纤维 $|k|\le d$。由一维 Fourier 区间投影的 Hilbert–Schmidt 上盖，任一固定平移的长度 $4\rho$ 的位置区间都至多取走 $C\rho d$ 倍的平方范数。按内部乘法谱积分即可。可先把 $|k|\le d$ 之外删去，再作内部交换谱分解，无需 $\mu$ 与质量对易。后文对随机剖面亦用这一点。

## 只在真空腿磨光

对两项期望中的 $F,B$ 各自沿物理时间平移磨光，核为非负光滑概率，支撑在 $[-h,h]$，$h=L^{1-\beta}/32$，采用同一固定核伸缩。两次磨光总共只花
$$
                      C K^2(\delta+h/L) .                           \tag{4}
$$
例如暂写 $F',B'$ 为已经共同沿 $n$ 移过 $|t|\le L/16$ 的两算子。先使用 $A_-$ 的制备，把 $B'$ 改动前后的期望各写成
$\langle\Omega,A_-^* F' A_-\,\tau_{s e_0}(B')\Omega\rangle+O(K\delta)$。
在 $|s|< L/8$，$A_-^* F' A_-$ 与 $\tau_{s e_0}(B')$ 对易。真空式在上半盘用正能量，在下半盘交换次序，连续粘合得到整盘解析函数，上盖 $K^2$。故 $|s|\le h$ 时变化至多 $C K^2 h/L$。再改 $F'$ 时用 $A_+$。无须估计 $A_\pm$ 的能量图。

取 $d=L^{-1+2\beta}$。两枚磨光算子仍在 (2) 的区域中，在其真空向量与伴随真空向量上删除 $D>d$ 只花 $C_N(hd)^{-N}$，由时间 Fourier 乘子即可。故在 (2) 以 $V_g$ 代 $V_t=e^{itb}$ 只花
$$
        C K^2\big((L\rho d^2)^{1/2}+C_N(hd)^{-N}\big)
                                  \le C_\theta K^2 L^{-\beta/2}
$$
的矩阵元误差，这里替换的是左边第一项。再用 $\|(V_g-1)w\|\le q$、(2) 在 $g,t$ 上的两式、(4) 及 $t$ 可反号即得 (1)。

## 截锥制备的特例

沿用本端 [窄能带 (1)](../seam/soft.md)，版本 `3c2a7f19`，以及 07 [支撑 (5)–(6)](../../20261211-ising-c4-07-radial-comparison/lattice/support.md)，`e6a49916`。固定 $c>0$ 和推进 Gaussian $h$，$A\in\mathcal M(C_c)$ 一致有界，$w=V_+\Omega=V_-\Omega$。则 (1) 可取 $A_\pm=V_\pm$，$\delta=0$，且所有整数 $m\ge0$ 满足
$$
              \|Q^m w\|\le C_{m,h,c}\|A\| .                         \tag{5}
$$
具体将积分向上移 $i\pi/2$。楔半圈内 $U_z A\Omega$ 有共同上盖。若 $A= e^{icQ} A_0 e^{-icQ}$，$A_0$ 在右楔，则
$$
       w=\int h(s-i\pi/2)U_s e^{-cQ} U_{i\pi/2} A_0\Omega\,ds .
$$
用 $Q^m U_s=e^{-ms}U_s Q^m$ 和 Gaussian 的指数矩即得 (5)。故对这份精确制备，(1) 的误差是 $L$ 的严格负幂。另一条[频带版](match.md)还允许在交叉算子自身作宏观以上位移。

**界线。** 若只知道 $W_\pm(L/4)$ 上的真空误差，交换子制备给出的楔会改变 $u$ 切口。此时 (2) 的固定基面条件没有保证。两根或三根不同轴的同一向量若分别仅有逼近精度 $\delta$，则 (1) 中该项在逐层求和前须另处理。此稿给逐积，不直接给两楔并生代数的整体态范数，不单独证明 Comparator C。
