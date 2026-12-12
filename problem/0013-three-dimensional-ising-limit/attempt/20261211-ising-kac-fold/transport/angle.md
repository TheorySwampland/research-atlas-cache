# 平均过心切口线性控制所有固定磁矩

这一页只用[两侧条件曲率](score.md)、[全尺度二点上盖](hemisphere.md)和真实边际的矩界。三维中两个方向夹角的倒数可积，所以能在**有限表**上把所有光滑磁矩之差直接上盖于一枚非负数的平方根。无需从有限表到切线的定量速度，也无需格胞旋转对称。

## 让参考窗成为一个精确坐标

令 $\psi$ 为固定正高斯参考窗。取有限球 $D=B_L(0)$，$L\ge1$，用 $d\omega=\psi(x)\,d^3x$ 而非普通体积作白噪声控制测度。取两层中心化报告
$$
       U=\epsilon X_R+W,\qquad V=\epsilon Y_S+W',\qquad
       X_R(x)=u_{R,L}\sigma_{\lfloor Rx\rfloor},\quad
                  \operatorname{Var}\int_D X_R\,d\omega=1 .
$$
另一层同样规定 $u_{S,L}$。$u_{R,L}$ 取正，和题面格胞密度单位一致可比。全球参考窗的准确转换见末节。取固定 $\epsilon>0$ 充分小。事实上
$$
 E X_R(x)X_R(y)\le C(1+|x-y|^{-2b}),\quad b<3/4 ,
 \qquad
 \sup_x\int_D(1+|x-y|^{-2b})\,d\omega(y)\le C .
$$
前式对相距大于一的点只需统一常数。正归一因子由参考窗单位下的正内球下盖和上述积分上盖控制。故单层信号乘 $\epsilon$ 后的协方差算子范数可以取到至多 $1/2$，常数与 $R,S,L$ 无关。弱信号曲率估计仍成立。

在两格共同细化格胞的归一指标上取保持边际的正核桥 $\pi$，费用奖励为 $\lambda\langle U,V\rangle_{L^2(\omega)}$，$\lambda\ge1$。对每个单位法向 $\theta$，将表再按过心平面分成 $A_\theta,B_\theta$ 两半。新添的纯噪声方向在两层之间独立于旧桥，按同一相关系数 $a$ 耦合，
$$
                 a^2+a/\lambda=1,\qquad 0<a<1.
$$
这是[单半球稿](hemisphere.md)的正核补齐。记 $d\theta$ 为球面均匀概率，令
$$
            \mathcal J=\int I_\pi(V_{A_\theta};V_{B_\theta}\mid U)
                                                           \,d\theta . \tag{1}
$$
这里每一角度只需有限表，亦可先在格胞表的正交补上配准整份白噪声，再读两个半球。两种做法的互信息相等。积分可测，例如对各格胞内两片的质量取归一指标，将原坐标及一枚正交纯噪声坐标作二维旋转，系数由两片的质量比确定。零质量方向删去即可。

**结论。** 有不依赖表尺寸的常数，使
$$
 \boxed{\qquad \lambda^{-1}\le C_\epsilon\sqrt{\mathcal J},\qquad
 \left| E\prod_{i=1}^m X_R(f_i)-E\prod_{i=1}^m Y_S(f_i)\right|
    \le C_{m,\epsilon}\sqrt{\mathcal J}\prod_i\|f_i\|_\infty .
 \qquad}                                                            \tag{2}
$$
此处 $X_R(f)=\int_D f X_R\,d\omega$。对读数集合中任何固定光滑紧支普通体窗，只须将窗除以 $\psi$。本页未证明 $\mathcal J$ 有所需的衰减。

## 角度给出的核估计

补齐白噪声，记 $m(U)=E_\pi[V\mid U]$、$J=\nabla m$，则
$$
                     N=J-aI
$$
在原有限格胞表上有支撑，其余正交补恒为零。因而有有限秩核 $N(x,y)$。由[条件互信息下盖 (5)](score.md)作用于 $V$ 给出 $U$ 后的条件律，
$$
   E\|\mathbf1_{A_\theta}N\mathbf1_{B_\theta}\|_{\rm HS}^2
                \le C I_\pi(V_{A_\theta};V_{B_\theta}\mid U).
$$
这里右边不含反方向。设 $\alpha(x,y)\in[0,\pi]$ 为两个位置向量的夹角，则均匀法向把 $x$ 放在正侧、$y$ 放在负侧的概率为 $\alpha(x,y)/(2\pi)$。因此
$$
        E\iint \alpha(x,y)|N(x,y)|^2\,d\omega(x)d\omega(y)
                                                \le C\mathcal J .    \tag{3}
$$
另一方面 $\sup_{y\ne0}\int \alpha(x,y)^{-1}\,d\omega(x)\le C$，因为球面角度积分只需 $\int_0^\pi(\sin u)/u\,du<\infty$。对每个 $y$ 作加权 Cauchy，得
$$
                  E\|N^* f\|_2^2\le C\|f\|_\infty^2\mathcal J .
 \tag{4}
$$
用第一边际 Poincaré 于 $m(U)(f)-a U(f)$，它中心化，故
$$
          E|m(U)(f)-a U(f)|^2\le C\|f\|_\infty^2\mathcal J .        \tag{5}
$$
若 $f$ 不在已有表内，可补一个正交纯噪声坐标。左侧的纯噪声部分本身抵消。

## 一份方差消除有限强度误差

记 $U_1=U(\mathbf1)$、$V_1=V(\mathbf1)$。$E U_1^2=E V_1^2=\omega(D)+\epsilon^2$。由全方差公式，
$$
 E V_1^2= E[m(U)(\mathbf1)^2]+\lambda^{-1}E\langle\mathbf1,J\mathbf1\rangle
        = a^2 E U_1^2+\lambda^{-1}a\omega(D)+O(\sqrt{\mathcal J}).
$$
用到 (4)–(5) 及条件 Jensen 的一致二次上盖。代入 $1-a^2=a/\lambda$ 得
$$
                    \epsilon^2 a/\lambda\le C\sqrt{\mathcal J}.
$$
由于 $a\ge(\sqrt5-1)/2$，得到 (2) 第一条。必须保留上式中噪声方差的 $a/\lambda$ 项。

对 $\|f_i\|_\infty\le1$，条件于 $U$ 将 $\prod V(f_i)$ 在 $m(U)$ 处展开。一次项的条件均值为零，二次以上各项的期望绝对值均为 $O_m(\lambda^{-1})$，由[弱信号曲率](score.md)给出的条件中心次高斯界及边际固定阶矩上盖。再以 (5) 逐个替换 $m(U)(f_i)$，由 Cauchy 及高矩支付。于是
$$
          \left|E\prod_i V(f_i)-E\prod_i U(f_i)\right|
              \le C_m(\lambda^{-1}+\sqrt{\mathcal J})
              \le C_{m,\epsilon}\sqrt{\mathcal J}.
$$
两侧各自都有同样独立白噪声。展开成高斯配对与信号矩，依次数归纳扣去低阶，除以 $\epsilon^m$，得到 (2) 第二条。

## 题面换算及倍率判据

$R\to\infty$ 时若取 $L\ge R$，将全球格点参考窗换成这里的球内格胞窗，按原单位计算的二次均方根误差为 $O(1/R)$。确实先控制球外高斯尾，再在每个格胞用一阶导数及正二点上盖。参考窗两种标准差均有正下盖，故更换单位也只需 $O(1/R)$。对每枚固定光滑紧支普通体窗，同一比较加 Wick 上盖给任意固定阶矩的 $O_{\mathbf f}(1/R)$ 误差。共同的 $L$ 可取 $R+S$。

于是对题面单位的格点矩 $M_R(\mathbf f)$，
$$
       |M_R(\mathbf f)-M_S(\mathbf f)|
              \le C_{\mathbf f,\epsilon}
              \big(R^{-1}+S^{-1}+\sqrt{\mathcal J(R,S,\lambda)}\big).
 \tag{6}
$$
固定非负分离双窗的二点值上下有界，按该双窗另作规范时同式成立。特别可以给[二倍三倍速度稿](../../20261211-conformal-locality/choice/variation/speed.md)中的有限表统一代入 (6)。若对任一 $\lambda_{j,k}\ge1$ 的选择有
$$
         \sum_j \max_{k=2,3}
                     \sqrt{\mathcal J(2^j,k2^j,\lambda_{j,k})}<\infty ,
$$
则由该稿 (1) 的速度可积性得 C。只要存在一组这样的选择即够，亦可在每对网格分别取 $\lambda\ge1$ 的下确界。若仅有上述最大项趋零，则由同一速度稿得到每枚切线各自的尺度律。这两项使用其原格速度结论，保留对应核验状态。仅比较任意两半径的式 (6) 不依赖该稿。
