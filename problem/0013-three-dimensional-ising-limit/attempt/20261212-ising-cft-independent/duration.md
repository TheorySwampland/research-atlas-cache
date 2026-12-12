# 线性于持续时间的标量扣除

沿用[热向量](vector.md)。给定空间上的有界紧支实函数 $b$，令 $b_t(v,x)=\mathbf1_{0<v<t} b(x)$，空间变量 $x\in\mathbb R^2$。时间坐标 $v\in\mathbb R$。记
$$
 \begin{aligned}
     W_{ab}(v)&=\iint a(x)K_X(v,x-y)b(y)\,d^2x\,d^2y\quad(v>0),\\
     q_b(t)&=2\int_0^\infty
             [(t-v)_+-t(1-v)_+] W_{bb}(v)\,dv .
 \end{aligned}
 \tag{1}
$$
长度一只是减法基准。时间反射给 $W_{ab}=W_{ba}$，且 $W_{bb}\ge0$，因为可在离面 $v/2$ 的两枚平行层取磁平方逼近热插入并作反射。固定 $b$ 的支撑和幅度，对 $0<v\le1$ 有
$$
          |W_{ab}(v)|\le C v^{2-2d},\qquad
          \int_0^1 v |W_{ab}(v)|\,dv<\infty .
$$
这里可用[输入 (5)](input.md)及平面内分壳，大距离上有界。由 $d<2$，(1) 绝对收敛。特别 $q_b(1)=0$ 且 $q_b(t)\to0$ 当 $t\downarrow0$。

## 从整格扣除到时间切割

[热向量](vector.md)用全部临界方差归一。为了拼接，改用
$$
        \mathcal U_t(b;F)
              =e^{q_b(t)/2}\mathcal V(b_t;\tau_t F).
 \tag{2}
$$
其格上版本直接在线性时间内扣去单位时间方差。确切地，以水平键的空间表 $b_R$ 取格胞平均，时间 $t_R=n/R$ 取 $1,\ldots,n$ 层，单位时间取 $l=\lfloor R\rfloor$ 层。置
$$
        c_R(b)=\frac Rl Q_R(b_{l/R},b_{l/R}).
$$
则对于 $t_R\to t$，
$$
       Q_R(b_{t_R},b_{t_R})-t_R c_R(b)\longrightarrow q_b(t).
 \tag{3}
$$
这是按层差 $k$ 计数。令 $W^R_{bb}(k)$ 为第零层和第 $k$ 层按 $R^{-2}b_R$ 权的 $Y_{R,e}$ 之和的协方差。则 (3) 左端等于
$$
  \frac1R\sum_{k\in\mathbb Z}\left[
       (t_R-|k|/R)_+ - \frac{t_R R}{l}(l/R-|k|/R)_+
           \right] W^R_{bb}(k).
$$
$k=0$ 系数消失，其余括号在紧时间段为 $O(|k|/R)$，$|W^R_{bb}(k)|\le C ((1+|k|)/R)^{2-2d}$ 于 $|k|\le R$。后者用[双热标](pair.md#一个或两个标签)的分离投影及格距处的确定性上盖。故近零和一致小，余部用[分离插入](input.md)即得 (3)。增删有界枚端层也成立，因为一层与全部有界时间段的方差交叉项至多
$C R^{-2}\sum_{|k|\le C'R}|W^R_{bb}(k)|=o(1)$。

(1) 的时间切割式为
$$
     q_b(t+u)=q_b(t)+q_b(u)
                     +2\int_0^t\!\int_0^u W_{bb}(v+w)\,dv\,dw .
 \tag{4}
$$
可先将 $v=0$ 附近奇异核截去再用跨面可积。右边双积分正好是[向量内积 (1)](vector.md)中两侧相邻时间段的跨面对项。

## 多段

取 $b(v,x)=b_j(x)$ 在 $0=v_0<v_1<\cdots<v_m=T$ 所给各段上为常剖面，记 $t_j=v_j-v_{j-1}$。有限段数时将 (2) 内的 $q_b(t)$ 改成
$$
     Q[b]=\sum_j q_{b_j}(t_j)+
          2\sum_{i<j}\int_{v_{i-1}}^{v_i}\!\!\int_{v_{j-1}}^{v_j}
                       W_{b_i b_j}(w-v)\,dw\,dv .
 \tag{5}
$$
这使拼接时恰好多一项两段间的全协方差乘二。在格上对应的扣除是 $\sum_j t_j^R c_R(b_j)$，时间对齐到整层。改用以下无自对角的表达式也有用。令 $b_v=b(v,\cdot)$，$W_{b_v}=W_{b_v b_v}$，有
$$
 \begin{aligned}
 Q[b]={}&
    \int_0^T\int_0^\infty
       [\mathbf1_{h<v}+\mathbf1_{h<T-v}-2(1-h)_+]
                               W_{b_v}(h)\,dh\,dv\\
    &-\int_{0<v<w<T} W_{b_v-b_w,b_v-b_w}(w-v)\,dv\,dw .
 \end{aligned}
 \tag{6}
$$
由对称双线性形式极化即得。第一项在剖面共同有界且紧支时由固定常数上盖，常数可依赖 $T$，不依赖分段数。因为方括号绝对值在 $v$ 上的积分是 $O_T(h)$ 于零附近。第二项非正，有限分段时按切面可积。两种温度的快速交替将直接用此项检测热协方差的奇异性。
